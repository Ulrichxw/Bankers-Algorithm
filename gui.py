import tkinter as tk
from tkinter import ttk, messagebox

from BankersAlgorithm import (
    CalculateNeed,
    TotalAllocated,
    AvailableResources,
    isSafeState,
    fmt,
)


class App:

    def __init__(self, root):
        self.root = root
        self.root.title("Banker's Algorithm")
        self.root.geometry("900x700")

        self.alloc_entries = []
        self.max_entries = []

        self.build_setup_frame()
        self.build_input_container()
        self.build_results_frame()

    def build_setup_frame(self):
        setup = ttk.LabelFrame(self.root, text="System Setup")
        setup.pack(fill="x", padx=10, pady=5)

        ttk.Label(setup, text="Processes").grid(row=0, column=0)
        self.ent_n = ttk.Entry(setup, width=6)
        self.ent_n.grid(row=0, column=1)

        ttk.Label(setup, text="Resources").grid(row=0, column=2)
        self.ent_m = ttk.Entry(setup, width=6)
        self.ent_m.grid(row=0, column=3)

        ttk.Button(
            setup, text="Create Tables", command=self.create_tables
        ).grid(row=0, column=4, padx=10)

    def build_input_container(self):
        self.container = ttk.Frame(self.root)
        self.container.pack(fill="x", padx=10, pady=10)

    def build_results_frame(self):
        result_frame = ttk.LabelFrame(self.root, text="Results")
        result_frame.pack(fill="both", expand=True, padx=10, pady=10)

        columns = ("Process", "Allocation", "Maximum", "Need")
        self.table = ttk.Treeview(
            result_frame, columns=columns, show="headings", height=8
        )
        for col in columns:
            self.table.heading(col, text=col)
        self.table.column("Process", width=100, anchor="center")
        self.table.column("Allocation", width=180, anchor="center")
        self.table.column("Maximum", width=180, anchor="center")
        self.table.column("Need", width=180, anchor="center")
        self.table.pack(fill="x", padx=10, pady=10)

        self.output = tk.Text(result_frame, height=10)
        self.output.pack(fill="both", expand=True, padx=10, pady=5)



    def make_grid(self, title_row, label):
        """Create an n x m grid of entry boxes and return them."""
        ttk.Label(self.container, text=label).grid(row=title_row, column=0)
        entries = []
        for i in range(self.n):
            row = []
            ttk.Label(self.container, text=f"P{i}").grid(
                row=title_row + i + 1, column=0
            )
            for j in range(self.m):
                e = ttk.Entry(self.container, width=5)
                e.grid(row=title_row + i + 1, column=j + 1)
                row.append(e)
            entries.append(row)
        return entries

    def create_tables(self):
        for w in self.container.winfo_children():
            w.destroy()
        self.alloc_entries.clear()
        self.max_entries.clear()

        try:
            self.n = int(self.ent_n.get())
            self.m = int(self.ent_m.get())
            if self.n < 1 or self.m < 1:
                raise ValueError
        except ValueError:
            messagebox.showerror("Error", "Enter valid numbers")
            return

        ttk.Label(self.container, text="Total Resources").grid(row=0, column=0)
        self.total_entry = ttk.Entry(self.container, width=25)
        self.total_entry.grid(row=0, column=1, columnspan=self.m)

        self.alloc_entries = self.make_grid(1, "Allocation")
        offset = self.n + 2
        self.max_entries = self.make_grid(offset, "Max")

        ttk.Button(
            self.container, text="Compute", command=self.compute
        ).grid(row=offset + self.n + 1, column=0, pady=10)



    def read_inputs(self):
        """Return (total, alloc, maxm) or None if the input is invalid."""
        try:
            total = list(map(int, self.total_entry.get().split()))
            alloc = [[int(e.get()) for e in row] for row in self.alloc_entries]
            maxm = [[int(e.get()) for e in row] for row in self.max_entries]
        except ValueError:
            messagebox.showerror("Error", "Invalid Input")
            return None

        if len(total) != self.m:
            messagebox.showerror(
                "Error", f"Total Resources needs {self.m} values"
            )
            return None
        return total, alloc, maxm



    def compute(self):
        inputs = self.read_inputs()
        if inputs is None:
            return
        total, alloc, maxm = inputs

        #Validations that is included here is to show the pop up messages.
        #For checking if any allocation exceeds the maximum.
        for i in range(len(alloc)):
            for j in range(len(alloc[i])):
                if alloc[i][j] > maxm[i][j]:
                    messagebox.showerror(
                        "Input Error",
                        f"Allocation[P{i}][R{j}] exceeds Max[P{i}][R{j}]"
                    )
                    return
        # For checking if the sum of allocation exceeds total resources
        total_alloc = TotalAllocated(alloc)
        for j in range(len(total)):
            if total_alloc[j] > total[j]:
                messagebox.showerror(
                    "Input Error",
                    "Allocation column sums exceed Total Resources."
                )
                return
        
        # From BankersAlgorithm.py, we calculate the need, total allocated and available resources.
        need = CalculateNeed(alloc, maxm) #Need matrix
        total_alloc = TotalAllocated(alloc) #Total allocated resources
        available = AvailableResources(total, alloc) #Available resources
        log = [] #Log for storing algorithm steps
        isSafeState(need, available, alloc, log) #Determines if it is in a safe state and logs the steps of the algorithm

        self.show_table(alloc, maxm, need)
        self.show_output(total, total_alloc, available, log)

    def show_table(self, alloc, maxm, need):
        for item in self.table.get_children():
            self.table.delete(item)
        for i in range(self.n):
            self.table.insert(
                "",
                "end",
                values=(f"P{i}", fmt(alloc[i]), fmt(maxm[i]), fmt(need[i])),
            )

    def show_output(self, total, total_alloc, available, log):
        self.output.delete("1.0", tk.END)
        self.output.insert(tk.END, f"Total = {fmt(total)}\n\n")
        self.output.insert(
            tk.END, f"Total Allocated = {fmt(total_alloc)}\n\n"
        )
        self.output.insert(
            tk.END,
            f"Available = Total - Total Allocated = {fmt(available)}\n\n",
        )
        self.output.insert(tk.END, "\n" + "\n".join(log))


if __name__ == "__main__":
    root = tk.Tk()
    App(root)
    root.mainloop()
