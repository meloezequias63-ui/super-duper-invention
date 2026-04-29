import random
import tkinter as tk
from tkinter import ttk, messagebox
import numpy as np

from .motion_library import default_templates
from .coupling import CouplingMapper
from .planner import CooperativePlanner
from .database import ExperimentDB
from .models import HandState


def simulate_hand_state(theta: np.ndarray) -> HandState:
    thumb = max(0, min(100, theta[0] + random.uniform(-2, 2)))
    finger = max(0, min(100, np.mean(theta[1:]) + random.uniform(-2, 2)))
    tension = max(0, min(100, finger * 0.9 + random.uniform(-5, 5)))
    contact = finger > 20
    slip = tension < 10 and contact
    stable = contact and not slip
    return HandState(thumb, finger, tension, contact, slip, stable)


def main() -> None:
    templates = default_templates()
    mapper = CouplingMapper()
    planner = CooperativePlanner(mapper)
    db = ExperimentDB()

    root = tk.Tk()
    root.title('双驱欠驱动链式五指灵巧手协同控制软件V1.0')
    root.geometry('920x560')

    left = ttk.Frame(root, padding=10)
    center = ttk.Frame(root, padding=10)
    right = ttk.Frame(root, padding=10)
    bottom = ttk.Frame(root, padding=10)
    left.grid(row=0, column=0, sticky='ns')
    center.grid(row=0, column=1, sticky='nsew')
    right.grid(row=0, column=2, sticky='ns')
    bottom.grid(row=1, column=0, columnspan=3, sticky='ew')
    root.grid_rowconfigure(0, weight=1)
    root.grid_columnconfigure(1, weight=1)

    ttk.Label(left, text='动作模式').pack(anchor='w')
    mode_var = tk.StringVar(value='握拳模式')
    for name in templates:
        ttk.Radiobutton(left, text=name, value=name, variable=mode_var).pack(anchor='w')

    log = tk.Text(center, height=20, width=60)
    log.pack(fill='both', expand=True)

    status = {
        'thumb': tk.StringVar(value='-'),
        'finger': tk.StringVar(value='-'),
        'tension': tk.StringVar(value='-'),
        'contact': tk.StringVar(value='-'),
        'slip': tk.StringVar(value='-'),
        'stable': tk.StringVar(value='-'),
    }
    ttk.Label(right, text='状态监测').pack(anchor='w')
    for k, v in status.items():
        ttk.Label(right, text=f'{k}:').pack(anchor='w')
        ttk.Label(right, textvariable=v).pack(anchor='w', pady=(0, 4))

    def run_mode() -> None:
        mode = mode_var.get()
        template = templates[mode]
        cmd = planner.plan(template)
        u = np.array([cmd.actuator_1, cmd.actuator_2])
        theta = mapper.map_to_pose(u)
        measured = theta + np.random.normal(0, 1.0, size=5)
        mapper.update_matrix(measured, u)
        state = simulate_hand_state(measured)
        err = float(np.linalg.norm(measured - theta))
        db.save(mode, cmd, state, err)

        status['thumb'].set(f'{state.thumb_bend:.2f}')
        status['finger'].set(f'{state.finger_closure:.2f}')
        status['tension'].set(f'{state.tension:.2f}')
        status['contact'].set(str(state.contact))
        status['slip'].set(str(state.slip))
        status['stable'].set(str(state.stable))

        log.insert('end', f'[{mode}] u=({cmd.actuator_1:.2f},{cmd.actuator_2:.2f}) pwm=({cmd.pwm_1},{cmd.pwm_2}) err={err:.3f}\n')
        log.see('end')

    def export_data() -> None:
        db.export_csv()
        messagebox.showinfo('导出完成', '已导出 experiments.csv')

    ttk.Button(bottom, text='执行模式', command=run_mode).pack(side='left', padx=4)
    ttk.Button(bottom, text='导出CSV', command=export_data).pack(side='left', padx=4)

    root.mainloop()
