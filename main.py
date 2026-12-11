import tkinter as tk
from tkinter import ttk
import random


def sorting_steps(a, method):
    if method == 'Bubble Sort':
        for end in range(len(a)-1, 0, -1):
            changed = False
            for j in range(end):
                yield j, j+1, False
                if a[j] > a[j+1]:
                    a[j], a[j+1] = a[j+1], a[j]
                    changed = True
                    yield j, j+1, True
            if not changed:
                break
    elif method == 'Selection Sort':
        for i in range(len(a)-1):
            smallest = i
            for j in range(i+1, len(a)):
                yield smallest, j, False
                if a[j] < a[smallest]:
                    smallest = j
            if smallest != i:
                a[i], a[smallest] = a[smallest], a[i]
                yield i, smallest, True
    else:
        for i in range(1, len(a)):
            j = i
            while j > 0:
                yield j-1, j, False
                if a[j-1] <= a[j]:
                    break
                a[j-1], a[j] = a[j], a[j-1]
                yield j-1, j, True
                j -= 1


class SortLab:
    def __init__(self, root):
        self.root = root
        root.title('SortLab | Interactive Sorting Simulator')
        root.geometry('850x560')
        root.minsize(680, 480)
        root.configure(bg='#172033')
        self.method = tk.StringVar(value='Bubble Sort')
        self.speed = tk.IntVar(value=60)
        self.count = tk.IntVar(value=15)
        self.status = tk.StringVar()
        self.stats = tk.StringVar()
        self.description = tk.StringVar()
        self.job = None
        self.steps = None
        self.paused = False
        self.finished = False
        tk.Label(root, text='SortLab', font=('Arial', 28, 'bold'), bg='#172033', fg='white').pack(pady=(16,0))
        tk.Label(root, text='Explore how sorting algorithms work', bg='#172033', fg='#b8c8df').pack(pady=(0,12))
        controls = ttk.Frame(root, padding=10)
        controls.pack(fill='x', padx=18)
        self.menu = ttk.Combobox(controls, textvariable=self.method, values=['Bubble Sort','Selection Sort','Insertion Sort'], state='readonly', width=16)
        self.menu.grid(row=0,column=0,padx=5)
        self.menu.bind('<<ComboboxSelected>>', lambda e: self.explain())
        ttk.Label(controls,text='Speed').grid(row=0,column=1)
        ttk.Scale(controls,from_=1,to=100,variable=self.speed).grid(row=0,column=2,padx=5)
        ttk.Label(controls,text='Bars').grid(row=0,column=3)
        ttk.Spinbox(controls,from_=5,to=30,textvariable=self.count,width=5,state='readonly').grid(row=0,column=4,padx=5)
        ttk.Button(controls,text='New array',command=self.reset).grid(row=1,column=0,pady=8)
        self.start_button = ttk.Button(controls,text='Start',command=self.start)
        self.start_button.grid(row=1,column=1,columnspan=2)
        self.pause_button = ttk.Button(controls,text='Pause',command=self.pause,state='disabled')
        self.pause_button.grid(row=1,column=3,columnspan=2)
        tk.Label(root,textvariable=self.description,bg='#172033',fg='white',wraplength=650).pack(pady=8)
        self.canvas = tk.Canvas(root,bg='#101827',highlightthickness=0)
        self.canvas.pack(fill='both',expand=True,padx=18,pady=5)
        self.canvas.bind('<Configure>',lambda e:self.draw())
        tk.Label(root,text='Blue: values    |    Yellow: comparison    |    Orange: swap    |    Green: sorted',bg='#172033',fg='#dbeafe').pack()
        tk.Label(root,textvariable=self.stats,bg='#172033',fg='white',font=('Arial',13,'bold')).pack(pady=5)
        tk.Label(root,textvariable=self.status,bg='#172033',fg='#b8c8df').pack(pady=(0,10))
        self.explain()
        self.reset()

    def explain(self):
        descriptions = {'Bubble Sort':'Compare neighboring values and swap them when out of order.', 'Selection Sort':'Find the smallest remaining value and move it into position.', 'Insertion Sort':'Insert each value into the sorted section using neighboring swaps.'}
        self.description.set(descriptions[self.method.get()])

    def reset(self):
        if self.job is not None:
            self.root.after_cancel(self.job)
        self.job = None
        self.steps = None
        self.paused = self.finished = False
        self.values = [random.randint(10,99) for _ in range(self.count.get())]
        self.comparisons = self.swaps = 0
        self.menu.configure(state='readonly')
        self.start_button.configure(state='normal')
        self.pause_button.configure(state='disabled',text='Pause')
        self.status.set('Ready — choose an algorithm and press Start.')
        self.update_stats()
        self.draw()

    def draw(self, active=(), swap=False):
        self.canvas.delete('all')
        w,h = self.canvas.winfo_width(),self.canvas.winfo_height()
        if w < 30 or h < 40:
            return
        width = (w-24)/len(self.values)
        for i,value in enumerate(self.values):
            x = 12+i*width
            y = h-20-value/100*(h-45)
            color = '#34d399' if self.finished else ('#fb923c' if swap else '#facc15') if i in active else '#60a5fa'
            self.canvas.create_rectangle(x+2,y,x+width-2,h-15,fill=color,outline='')
            self.canvas.create_text(x+width/2,y-9,text=str(value),fill='white',font=('Arial',9))

    def update_stats(self):
        self.stats.set(f'Comparisons: {self.comparisons}     |     Swaps: {self.swaps}')

    def start(self):
        self.steps = sorting_steps(self.values,self.method.get())
        self.finished = False
        self.start_button.configure(state='disabled')
        self.menu.configure(state='disabled')
        self.pause_button.configure(state='normal')
        self.tick()

    def tick(self):
        self.job = None
        try:
            i,j,swap = next(self.steps)
        except StopIteration:
            self.finished = True
            self.draw()
            self.status.set('Sorting complete! Generate a new array to try again.')
            self.pause_button.configure(state='disabled')
            self.menu.configure(state='readonly')
            return
        if swap:
            self.swaps += 1
        else:
            self.comparisons += 1
        self.update_stats()
        self.draw((i,j),swap)
        self.status.set('Swapping values' if swap else 'Comparing values')
        self.job = self.root.after(20+(100-self.speed.get())*5,self.tick)

    def pause(self):
        self.paused = not self.paused
        if self.paused:
            if self.job is not None:
                self.root.after_cancel(self.job)
                self.job = None
            self.pause_button.configure(text='Resume')
            self.status.set('Paused')
        else:
            self.pause_button.configure(text='Pause')
            self.tick()


if __name__ == '__main__':
    root = tk.Tk()
    SortLab(root)
    root.mainloop()
