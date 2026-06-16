# import tkinter as tk
# from tkinter import messagebox, scrolledtext
# from collections import deque
# import math

# # ─────────────────────────────────────────────
# #  DATA MODEL
# # ─────────────────────────────────────────────

# class Node:
#     def __init__(self, value=None, name=""):
#         self.value    = value
#         self.children = []
#         self.name     = name
#         self.x = self.y = 0

# # ─────────────────────────────────────────────
# #  TREE PARSER  — BFS / level-order format
# #
# #  User input convention:
# #    "1 3 3 2 3"
# #     ^           leading 1 = "1 root" (skipped)
# #       ^         root has 3 children
# #         ^ ^ ^   each child's child-count (BFS order)
# #
# #  For deeper trees, keep listing child-counts BFS order:
# #    "1 3 2 2 2 3 2 2"
# #       ^           root has 3 children
# #         ^ ^       child-1 has 2, child-2 has 2
# #             ^     child-3 has 3
# #               ^^  grandchildren counts ...
# #
# #  A node is a leaf when no token is left for it,
# #  or when its token is 0.
# # ─────────────────────────────────────────────

# def build_tree_from_input(structure_str, leaf_str):
#     """
#     BFS-order parser matching the user's input convention.

#     structure_str examples
#     ─────────────────────
#     "1 3 3 2 3"      classic 2-level (skip leading 1)
#     "3 3 2 3"        same, without leading 1
#     "1 2 2 2 2 2 2 2 2"  3-level balanced binary tree
#     "1 3 2 0 3 2 0 2 2 0"  mixed, 0 explicitly marks leaf
#     """
#     tokens      = list(map(int, structure_str.split()))
#     leaf_values = list(map(int, leaf_str.split()))

#     if not tokens:
#         raise ValueError("Structure string is empty.")

#     # Skip the conventional leading '1' (root-count header)
#     idx = 1 if (tokens[0] == 1 and len(tokens) > 1) else 0

#     root = Node(name="Root")
#     bfs_queue    = deque([root])   # nodes waiting for their child-count
#     token_queue  = deque(tokens[idx:])

#     while bfs_queue and token_queue:
#         node       = bfs_queue.popleft()
#         n_children = token_queue.popleft()
#         for _ in range(n_children):
#             child = Node()
#             node.children.append(child)
#             bfs_queue.append(child)

#     # Assign leaf values (BFS order among leaves)
#     leaf_idx = [0]
#     def _assign_leaves(node):
#         if not node.children:
#             node.value = leaf_values[leaf_idx[0]] if leaf_idx[0] < len(leaf_values) else 0
#             leaf_idx[0] += 1
#         for c in node.children:
#             _assign_leaves(c)

#     _assign_leaves(root)
#     return root


# def assign_nice_names(node, prefix="", depth=0):
#     """Rename nodes to A/B/C… style for shallow trees, path-style for deep ones."""
#     LETTERS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
#     if depth == 0:
#         node.name = "Root"
#     elif depth == 1:
#         # already set by parent call
#         pass
#     if not node.children:
#         return
#     for i, child in enumerate(node.children):
#         if depth == 0:
#             child.name = LETTERS[i] if i < len(LETTERS) else f"N{i}"
#         else:
#             child.name = f"{node.name}{LETTERS[i] if i < 26 else str(i)}"
#         assign_nice_names(child, child.name, depth+1)


# # ─────────────────────────────────────────────
# #  GUI
# # ─────────────────────────────────────────────

# PALETTE = {
#     "bg":       "#1e1e2e",
#     "panel":    "#2a2a3e",
#     "canvas":   "#16213e",
#     "node_def": "#4a9eff",
#     "node_vis": "#f0c040",
#     "node_ok":  "#3ecf78",
#     "node_cut": "#ff5c5c",
#     "edge":     "#5a5a7a",
#     "text":     "#e0e0f0",
#     "ab":       "#a0ffa0",
#     "log_bg":   "#12121e",
#     "log_fg":   "#c0ffc0",
#     "btn":      "#3a3a5e",
#     "btn_fg":   "#e0e0f0",
#     "accent":   "#7c4dff",
# }

# class AlphaBetaGUI:
#     NODE_RADIUS = 22

#     def __init__(self, root_tk):
#         self.root = root_tk
#         self.root.title("Alpha-Beta Pruning Visualizer")
#         self.root.configure(bg=PALETTE["bg"])

#         self.tree_root  = None
#         self.node_items = {}   # node → canvas oval id
#         self.text_items = {}   # node → canvas text id
#         self.ab_labels  = {}   # node → canvas text id  (α/β display)
#         self.events     = deque()

#         self._build_gui()

#     # ── layout ──────────────────────────────

#     def _build_gui(self):
#         top = tk.Frame(self.root, bg=PALETTE["panel"], padx=8, pady=8)
#         top.pack(fill="x", padx=6, pady=6)

#         def lbl(parent, text, **kw):
#             defaults = dict(bg=PALETTE["panel"], fg=PALETTE["text"],
#                             font=("Consolas", 10))
#             defaults.update(kw)
#             return tk.Label(parent, text=text, **defaults)

#         def entry(parent, width=52):
#             e = tk.Entry(parent, width=width,
#                          bg=PALETTE["bg"], fg=PALETTE["text"],
#                          insertbackground=PALETTE["text"],
#                          font=("Consolas", 10),
#                          relief="flat", bd=4)
#             return e

#         def btn(parent, text, cmd, accent=False):
#             bg = PALETTE["accent"] if accent else PALETTE["btn"]
#             return tk.Button(parent, text=text, command=cmd,
#                              bg=bg, fg=PALETTE["btn_fg"],
#                              activebackground=PALETTE["node_vis"],
#                              font=("Consolas", 10, "bold"),
#                              relief="flat", padx=8, pady=4,
#                              cursor="hand2")

#         # ── Row 0: structure input ──
#         lbl(top, "Tree Structure:").grid(row=0, column=0, sticky="e", padx=4)
#         self.structure_entry = entry(top)
#         self.structure_entry.grid(row=0, column=1, columnspan=3, sticky="ew", padx=4)

#         # ── Row 1: leaf values ──
#         lbl(top, "Leaf Values:").grid(row=1, column=0, sticky="e", padx=4)
#         self.leaf_entry = entry(top)
#         self.leaf_entry.grid(row=1, column=1, columnspan=3, sticky="ew", padx=4, pady=2)

#         # ── Row 2: hint label ──
#         hint = ("Format: 1 <root_children> <child1_children> <child2_children> …  (BFS order)\n"
#                 "e.g.  \"1 3 3 2 3\"  →  root→3 children with 3,2,3 leaves each\n"
#                 "Deeper: \"1 2 2 2 2 2 2 2 2\"  →  root→2→2 (balanced 3-level binary tree)")
#         lbl(top, hint, font=("Consolas", 8), fg="#8888aa",
#             justify="left").grid(row=2, column=1, columnspan=3, sticky="w")

#         # ── Row 3: action buttons ──
#         btn_frame = tk.Frame(top, bg=PALETTE["panel"])
#         btn_frame.grid(row=3, column=0, columnspan=4, pady=6, sticky="ew")

#         btn(btn_frame, "⚡ Load Demo",     self.load_demo).pack(side="left", padx=4)
#         btn(btn_frame, "🌳 Build Tree",    self.load_custom).pack(side="left", padx=4)
#         btn(btn_frame, "▶ Prepare Search", self.prepare_search, accent=True).pack(side="left", padx=4)
#         btn(btn_frame, "⏭ Next Step",      self.next_step).pack(side="left", padx=4)
#         btn(btn_frame, "⏩ Auto Run",       self.auto_run).pack(side="left", padx=4)
#         btn(btn_frame, "🔄 Reset Colors",   self.reset_colors).pack(side="left", padx=4)

#         # ── Row 4: result ──
#         self.result_label = lbl(top, "Result: —",
#                                 font=("Consolas", 11, "bold"), fg=PALETTE["node_ok"])
#         self.result_label.grid(row=4, column=0, columnspan=4, pady=2)

#         # ── Main area ──
#         main = tk.Frame(self.root, bg=PALETTE["bg"])
#         main.pack(fill="both", expand=True, padx=6, pady=(0,6))

#         # Canvas with scrollbars
#         cv_frame = tk.Frame(main, bg=PALETTE["bg"])
#         cv_frame.pack(side="left", fill="both", expand=True)

#         self.canvas = tk.Canvas(cv_frame, bg=PALETTE["canvas"],
#                                 highlightthickness=0)
#         h_scroll = tk.Scrollbar(cv_frame, orient="horizontal",
#                                 command=self.canvas.xview,
#                                 bg=PALETTE["panel"])
#         v_scroll = tk.Scrollbar(cv_frame, orient="vertical",
#                                 command=self.canvas.yview,
#                                 bg=PALETTE["panel"])
#         self.canvas.configure(xscrollcommand=h_scroll.set,
#                               yscrollcommand=v_scroll.set)
#         h_scroll.pack(side="bottom", fill="x")
#         v_scroll.pack(side="right",  fill="y")
#         self.canvas.pack(fill="both", expand=True)

#         # Log panel
#         log_frame = tk.Frame(main, bg=PALETTE["panel"])
#         log_frame.pack(side="right", fill="y", padx=(6,0))

#         lbl(log_frame, "  Algorithm Log", font=("Consolas",10,"bold")).pack(anchor="w")
#         self.log = scrolledtext.ScrolledText(
#             log_frame, width=36, height=30,
#             bg=PALETTE["log_bg"], fg=PALETTE["log_fg"],
#             font=("Consolas", 9),
#             relief="flat", bd=0,
#             insertbackground=PALETTE["text"]
#         )
#         self.log.pack(fill="both", expand=True)

#         # Legend
#         leg = tk.Frame(log_frame, bg=PALETTE["panel"], pady=4)
#         leg.pack(fill="x")
#         for color, label in [
#             (PALETTE["node_def"], "Default"),
#             (PALETTE["node_vis"], "Visiting"),
#             (PALETTE["node_ok"],  "Done / Leaf"),
#             (PALETTE["node_cut"], "Pruned"),
#         ]:
#             row = tk.Frame(leg, bg=PALETTE["panel"])
#             row.pack(anchor="w", padx=4)
#             tk.Canvas(row, width=14, height=14,
#                       bg=color, relief="flat",
#                       highlightthickness=0).pack(side="left", padx=2)
#             tk.Label(row, text=label, bg=PALETTE["panel"],
#                      fg=PALETTE["text"], font=("Consolas", 8)).pack(side="left")

#     # ── logging ──────────────────────────────

#     def write_log(self, text, tag="normal"):
#         self.log.insert(tk.END, text + "\n")
#         self.log.see(tk.END)

#     # ── demo tree ────────────────────────────

#     def load_demo(self):
#         # Classic 3-level demo: root→3 children with 3,2,3 leaves
#         structure = "1 3 3 2 3"
#         leaves    = "3 5 6 9 1 2 0 -1"
#         self.structure_entry.delete(0, tk.END)
#         self.structure_entry.insert(0, structure)
#         self.leaf_entry.delete(0, tk.END)
#         self.leaf_entry.insert(0, leaves)
#         self._load_and_draw(structure, leaves)

#     def load_custom(self):
#         try:
#             self._load_and_draw(
#                 self.structure_entry.get(),
#                 self.leaf_entry.get()
#             )
#         except Exception as exc:
#             messagebox.showerror("Parse Error", str(exc))

#     def _load_and_draw(self, structure_str, leaf_str):
#         self.tree_root = build_tree_from_input(structure_str, leaf_str)
#         assign_nice_names(self.tree_root)
#         self.events.clear()
#         self.log.delete("1.0", tk.END)
#         self.result_label.config(text="Result: —")
#         self._layout_tree()
#         self._redraw()

#     # ── layout ───────────────────────────────

#     def _layout_tree(self):
#         """Assign (x, y) to every node using a proper Reingold–Tilford-inspired
#         approach so nodes never overlap, even for deep or wide trees."""
#         # Collect nodes level by level
#         levels = []
#         self._collect_levels(self.tree_root, 0, levels)

#         depth = len(levels)
#         max_width = max(len(lv) for lv in levels)

#         R  = self.NODE_RADIUS
#         H_GAP = max(R * 4, 900 // max(max_width, 1))   # horizontal gap
#         V_GAP = max(120, 600 // max(depth, 1))          # vertical gap

#         canvas_w = H_GAP * (max_width + 1)
#         canvas_h = V_GAP * (depth + 1)

#         self.canvas.configure(scrollregion=(0, 0, canvas_w+60, canvas_h+60))

#         for d, nodes in enumerate(levels):
#             n = len(nodes)
#             total_w = (n - 1) * H_GAP
#             start_x = (canvas_w - total_w) / 2
#             for i, node in enumerate(nodes):
#                 node.x = start_x + i * H_GAP
#                 node.y = d * V_GAP + 60

#     def _collect_levels(self, node, depth, levels):
#         if len(levels) <= depth:
#             levels.append([])
#         levels[depth].append(node)
#         for c in node.children:
#             self._collect_levels(c, depth + 1, levels)

#     # ── drawing ──────────────────────────────

#     def _redraw(self):
#         self.canvas.delete("all")
#         self.node_items.clear()
#         self.text_items.clear()
#         self.ab_labels.clear()

#         self._draw_edges(self.tree_root)
#         self._draw_nodes(self.tree_root)

#     def _draw_edges(self, node):
#         for child in node.children:
#             self.canvas.create_line(
#                 node.x, node.y, child.x, child.y,
#                 fill=PALETTE["edge"], width=2
#             )
#             self._draw_edges(child)

#     def _draw_nodes(self, node):
#         R = self.NODE_RADIUS

#         oval = self.canvas.create_oval(
#             node.x-R, node.y-R, node.x+R, node.y+R,
#             fill=PALETTE["node_def"], outline="#ffffff", width=2
#         )

#         # Node label
#         label = node.name
#         if not node.children and node.value is not None:
#             label += f"\n{node.value}"

#         txt = self.canvas.create_text(
#             node.x, node.y,
#             text=label,
#             fill="#ffffff",
#             font=("Consolas", 8, "bold"),
#             justify="center"
#         )

#         # α/β label below node
#         ab = self.canvas.create_text(
#             node.x, node.y + R + 18,
#             text="α=-∞\nβ=+∞",
#             fill=PALETTE["ab"],
#             font=("Consolas", 7),
#             justify="center"
#         )

#         self.node_items[node] = oval
#         self.text_items[node] = txt
#         self.ab_labels[node]  = ab

#         for c in node.children:
#             self._draw_nodes(c)

#     def reset_colors(self):
#         for node, oval in self.node_items.items():
#             self.canvas.itemconfig(oval, fill=PALETTE["node_def"])
#         self._reset_ab_labels(self.tree_root)

#     def _reset_ab_labels(self, node):
#         if node in self.ab_labels:
#             self.canvas.itemconfig(self.ab_labels[node], text="α=-∞\nβ=+∞")
#         for c in node.children:
#             self._reset_ab_labels(c)

#     # ── canvas helpers ────────────────────────

#     def _set_color(self, node, color):
#         self.canvas.itemconfig(self.node_items[node], fill=color)

#     def _update_ab(self, node, alpha, beta):
#         a = "-∞" if alpha == -math.inf else str(alpha)
#         b = "+∞" if beta  ==  math.inf else str(beta)
#         self.canvas.itemconfig(
#             self.ab_labels[node],
#             text=f"α={a}\nβ={b}"
#         )

#     # ── alpha-beta event builder ──────────────

#     def _mark_pruned(self, node):
#         self.events.append(("prune", node))
#         for c in node.children:
#             self._mark_pruned(c)

#     def _build_events(self, node, alpha, beta, maximizing, depth=0):
#         indent = "  " * depth
#         self.events.append(("visit", node, indent, "MAX" if maximizing else "MIN"))

#         if not node.children:
#             self.events.append(("leaf", node))
#             return node.value

#         if maximizing:
#             value = -math.inf
#             for i, child in enumerate(node.children):
#                 score = self._build_events(child, alpha, beta, False, depth+1)
#                 value = max(value, score)
#                 alpha = max(alpha, value)
#                 self.events.append(("ab", node, alpha, beta))
#                 if beta <= alpha:
#                     for remain in node.children[i+1:]:
#                         self._mark_pruned(remain)
#                     break
#         else:
#             value = math.inf
#             for i, child in enumerate(node.children):
#                 score = self._build_events(child, alpha, beta, True, depth+1)
#                 value = min(value, score)
#                 beta  = min(beta, value)
#                 self.events.append(("ab", node, alpha, beta))
#                 if beta <= alpha:
#                     for remain in node.children[i+1:]:
#                         self._mark_pruned(remain)
#                     break

#         node.value = value
#         self.events.append(("done", node, value, "MAX" if maximizing else "MIN"))
#         return value

#     # ── controls ─────────────────────────────

#     def prepare_search(self):
#         if not self.tree_root:
#             messagebox.showinfo("No tree", "Please build or load a tree first.")
#             return

#         self.events.clear()
#         self.log.delete("1.0", tk.END)
#         self.reset_colors()

#         result = self._build_events(
#             self.tree_root, -math.inf, math.inf, True
#         )
#         self.result_label.config(text=f"Optimal Value = {result}")
#         self.write_log(f"{'─'*32}")
#         self.write_log(f"Search prepared. {len(self.events)} steps queued.")
#         self.write_log(f"Click 'Next Step' or 'Auto Run'.")

#     def next_step(self):
#         if not self.events:
#             return
#         ev   = self.events.popleft()
#         kind = ev[0]

#         if kind == "visit":
#             _, node, indent, role = ev
#             self._set_color(node, PALETTE["node_vis"])
#             self.write_log(f"{indent}▶ {node.name} [{role}]")

#         elif kind == "leaf":
#             _, node = ev
#             self._set_color(node, PALETTE["node_ok"])
#             self.write_log(f"  🍃 {node.name} = {node.value}")

#         elif kind == "ab":
#             _, node, a, b = ev
#             self._update_ab(node, a, b)
#             a_s = "-∞" if a == -math.inf else str(a)
#             b_s = "+∞" if b  ==  math.inf else str(b)
#             self.write_log(f"  ↔ {node.name}: α={a_s}, β={b_s}")

#         elif kind == "prune":
#             _, node = ev
#             self._set_color(node, PALETTE["node_cut"])
#             self.write_log(f"  ✂ PRUNED {node.name}")

#         elif kind == "done":
#             _, node, value, role = ev
#             self._set_color(node, PALETTE["node_ok"])
#             self.write_log(f"  ✔ {node.name} [{role}] → {value}")

#     def auto_run(self):
#         if not self.events:
#             return
#         self.next_step()
#         self.root.after(500, self.auto_run)


# # ─────────────────────────────────────────────
# #  ENTRY POINT
# # ─────────────────────────────────────────────

# if __name__ == "__main__":
#     root_tk = tk.Tk()
#     root_tk.geometry("1300x780")
#     AlphaBetaGUI(root_tk)
#     root_tk.mainloop()

import tkinter as tk
from tkinter import messagebox, scrolledtext
from collections import deque
import math

# ─────────────────────────────────────────────
#  DATA MODEL
# ─────────────────────────────────────────────

class Node:
    def __init__(self, value=None, name=""):
        self.value    = value
        self.children = []
        self.name     = name
        self.x = self.y = 0

# ─────────────────────────────────────────────
#  TREE PARSER  — BFS / level-order format
#
#  User input convention:
#    "1 3 3 2 3"
#     ^           leading 1 = "1 root" (skipped)
#       ^         root has 3 children
#         ^ ^ ^   each child's child-count (BFS order)
#
#  For deeper trees, keep listing child-counts BFS order:
#    "1 3 2 2 2 3 2 2"
#       ^           root has 3 children
#         ^ ^       child-1 has 2, child-2 has 2
#             ^     child-3 has 3
#               ^^  grandchildren counts ...
#
#  A node is a leaf when no token is left for it,
#  or when its token is 0.
# ─────────────────────────────────────────────

def build_tree_from_input(structure_str, leaf_str):
    """
    BFS-order parser matching the user's input convention.

    structure_str examples
    ─────────────────────
    "1 3 3 2 3"      classic 2-level (skip leading 1)
    "3 3 2 3"        same, without leading 1
    "1 2 2 2 2 2 2 2 2"  3-level balanced binary tree
    "1 3 2 0 3 2 0 2 2 0"  mixed, 0 explicitly marks leaf
    """
    tokens      = list(map(int, structure_str.split()))
    leaf_values = list(map(int, leaf_str.split()))

    if not tokens:
        raise ValueError("Structure string is empty.")

    # Skip the conventional leading '1' (root-count header)
    idx = 1 if (tokens[0] == 1 and len(tokens) > 1) else 0

    root = Node(name="Root")
    bfs_queue    = deque([root])   # nodes waiting for their child-count
    token_queue  = deque(tokens[idx:])

    while bfs_queue and token_queue:
        node       = bfs_queue.popleft()
        n_children = token_queue.popleft()
        for _ in range(n_children):
            child = Node()
            node.children.append(child)
            bfs_queue.append(child)

    # Assign leaf values (BFS order among leaves)
    leaf_idx = [0]
    def _assign_leaves(node):
        if not node.children:
            node.value = leaf_values[leaf_idx[0]] if leaf_idx[0] < len(leaf_values) else 0
            leaf_idx[0] += 1
        for c in node.children:
            _assign_leaves(c)

    _assign_leaves(root)
    return root


def assign_nice_names(node, prefix="", depth=0):
    """Rename nodes to A/B/C… style for shallow trees, path-style for deep ones."""
    LETTERS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    if depth == 0:
        node.name = "Root"
    elif depth == 1:
        # already set by parent call
        pass
    if not node.children:
        return
    for i, child in enumerate(node.children):
        if depth == 0:
            child.name = LETTERS[i] if i < len(LETTERS) else f"N{i}"
        else:
            child.name = f"{node.name}{LETTERS[i] if i < 26 else str(i)}"
        assign_nice_names(child, child.name, depth+1)


# ─────────────────────────────────────────────
#  GUI
# ─────────────────────────────────────────────

PALETTE = {
    "bg":       "#1e1e2e",
    "panel":    "#2a2a3e",
    "canvas":   "#16213e",
    "node_def": "#4a9eff",
    "node_vis": "#f0c040",
    "node_ok":  "#3ecf78",
    "node_cut": "#ff5c5c",
    "edge":     "#5a5a7a",
    "text":     "#e0e0f0",
    "ab":       "#a0ffa0",
    "log_bg":   "#12121e",
    "log_fg":   "#c0ffc0",
    "btn":      "#3a3a5e",
    "btn_fg":   "#e0e0f0",
    "accent":   "#7c4dff",
}

class AlphaBetaGUI:
    NODE_RADIUS = 22

    def __init__(self, root_tk):
        self.root = root_tk
        self.root.title("Alpha-Beta Pruning Visualizer")
        self.root.configure(bg=PALETTE["bg"])

        self.tree_root  = None
        self.node_items = {}   # node → canvas oval id
        self.text_items = {}   # node → canvas text id
        self.ab_labels  = {}   # node → canvas text id  (α/β display)
        self.events     = deque()

        self._build_gui()

    # ── layout ──────────────────────────────

    def _build_gui(self):
        top = tk.Frame(self.root, bg=PALETTE["panel"], padx=8, pady=8)
        top.pack(fill="x", padx=6, pady=6)

        def lbl(parent, text, **kw):
            defaults = dict(bg=PALETTE["panel"], fg=PALETTE["text"],
                            font=("Consolas", 10))
            defaults.update(kw)
            return tk.Label(parent, text=text, **defaults)

        def entry(parent, width=52):
            e = tk.Entry(parent, width=width,
                         bg=PALETTE["bg"], fg=PALETTE["text"],
                         insertbackground=PALETTE["text"],
                         font=("Consolas", 10),
                         relief="flat", bd=4)
            return e

        def btn(parent, text, cmd, accent=False):
            bg = PALETTE["accent"] if accent else PALETTE["btn"]
            return tk.Button(parent, text=text, command=cmd,
                             bg=bg, fg=PALETTE["btn_fg"],
                             activebackground=PALETTE["node_vis"],
                             font=("Consolas", 10, "bold"),
                             relief="flat", padx=8, pady=4,
                             cursor="hand2")

        # ── Row 0: structure input ──
        lbl(top, "Tree Structure:").grid(row=0, column=0, sticky="e", padx=4)
        self.structure_entry = entry(top)
        self.structure_entry.grid(row=0, column=1, columnspan=3, sticky="ew", padx=4)

        # ── Row 1: leaf values ──
        lbl(top, "Leaf Values:").grid(row=1, column=0, sticky="e", padx=4)
        self.leaf_entry = entry(top)
        self.leaf_entry.grid(row=1, column=1, columnspan=3, sticky="ew", padx=4, pady=2)

        # ── Row 2: hint label ──
        hint = ("Format: 1 <root_children> <child1_children> <child2_children> …  (BFS order)\n"
                "e.g.  \"1 3 3 2 3\"  →  root→3 children with 3,2,3 leaves each\n"
                "Deeper: \"1 2 2 2 2 2 2 2 2\"  →  root→2→2 (balanced 3-level binary tree)")
        lbl(top, hint, font=("Consolas", 8), fg="#8888aa",
            justify="left").grid(row=2, column=1, columnspan=3, sticky="w")

        # ── Row 3: action buttons ──
        btn_frame = tk.Frame(top, bg=PALETTE["panel"])
        btn_frame.grid(row=3, column=0, columnspan=4, pady=6, sticky="ew")

        btn(btn_frame, "⚡ Load Demo",     self.load_demo).pack(side="left", padx=4)
        btn(btn_frame, "🌳 Build Tree",    self.load_custom).pack(side="left", padx=4)
        btn(btn_frame, "▶ Prepare Search", self.prepare_search, accent=True).pack(side="left", padx=4)
        btn(btn_frame, "⏭ Next Step",      self.next_step).pack(side="left", padx=4)
        btn(btn_frame, "⏩ Auto Run",       self.auto_run).pack(side="left", padx=4)
        btn(btn_frame, "🔄 Reset Colors",   self.reset_colors).pack(side="left", padx=4)

        # ── Row 4: result ──
        self.result_label = lbl(top, "Result: —",
                                font=("Consolas", 11, "bold"), fg=PALETTE["node_ok"])
        self.result_label.grid(row=4, column=0, columnspan=4, pady=2)

        # ── Main area ──
        main = tk.Frame(self.root, bg=PALETTE["bg"])
        main.pack(fill="both", expand=True, padx=6, pady=(0,6))

        # Canvas with scrollbars
        cv_frame = tk.Frame(main, bg=PALETTE["bg"])
        cv_frame.pack(side="left", fill="both", expand=True)

        self.canvas = tk.Canvas(cv_frame, bg=PALETTE["canvas"],
                                highlightthickness=0)
        h_scroll = tk.Scrollbar(cv_frame, orient="horizontal",
                                command=self.canvas.xview,
                                bg=PALETTE["panel"])
        v_scroll = tk.Scrollbar(cv_frame, orient="vertical",
                                command=self.canvas.yview,
                                bg=PALETTE["panel"])
        self.canvas.configure(xscrollcommand=h_scroll.set,
                              yscrollcommand=v_scroll.set)
        h_scroll.pack(side="bottom", fill="x")
        v_scroll.pack(side="right",  fill="y")
        self.canvas.pack(fill="both", expand=True)

        # Log panel
        log_frame = tk.Frame(main, bg=PALETTE["panel"])
        log_frame.pack(side="right", fill="y", padx=(6,0))

        lbl(log_frame, "  Algorithm Log", font=("Consolas",10,"bold")).pack(anchor="w")
        self.log = scrolledtext.ScrolledText(
            log_frame, width=36, height=30,
            bg=PALETTE["log_bg"], fg=PALETTE["log_fg"],
            font=("Consolas", 9),
            relief="flat", bd=0,
            insertbackground=PALETTE["text"]
        )
        self.log.pack(fill="both", expand=True)

        # Legend
        leg = tk.Frame(log_frame, bg=PALETTE["panel"], pady=4)
        leg.pack(fill="x")
        for color, label in [
            (PALETTE["node_def"], "Default"),
            (PALETTE["node_vis"], "Visiting"),
            (PALETTE["node_ok"],  "Done / Leaf"),
            (PALETTE["node_cut"], "Pruned"),
        ]:
            row = tk.Frame(leg, bg=PALETTE["panel"])
            row.pack(anchor="w", padx=4)
            tk.Canvas(row, width=14, height=14,
                      bg=color, relief="flat",
                      highlightthickness=0).pack(side="left", padx=2)
            tk.Label(row, text=label, bg=PALETTE["panel"],
                     fg=PALETTE["text"], font=("Consolas", 8)).pack(side="left")

    # ── logging ──────────────────────────────

    def write_log(self, text, tag="normal"):
        self.log.insert(tk.END, text + "\n")
        self.log.see(tk.END)

    # ── demo tree ────────────────────────────

    def load_demo(self):
        # Classic 3-level demo: root→3 children with 3,2,3 leaves
        structure = "1 3 3 2 3"
        leaves    = "3 5 6 9 1 2 0 -1"
        self.structure_entry.delete(0, tk.END)
        self.structure_entry.insert(0, structure)
        self.leaf_entry.delete(0, tk.END)
        self.leaf_entry.insert(0, leaves)
        self._load_and_draw(structure, leaves)

    def load_custom(self):
        try:
            self._load_and_draw(
                self.structure_entry.get(),
                self.leaf_entry.get()
            )
        except Exception as exc:
            messagebox.showerror("Parse Error", str(exc))

    def _load_and_draw(self, structure_str, leaf_str):
        self.tree_root = build_tree_from_input(structure_str, leaf_str)
        assign_nice_names(self.tree_root)
        self.events.clear()
        self.log.delete("1.0", tk.END)
        self.result_label.config(text="Result: —")
        self._layout_tree()
        self._redraw()

    # ── layout ───────────────────────────────

    def _layout_tree(self):
        """Assign (x, y) to every node using a proper Reingold–Tilford-inspired
        approach so nodes never overlap, even for deep or wide trees."""
        # Collect nodes level by level
        levels = []
        self._collect_levels(self.tree_root, 0, levels)

        depth = len(levels)
        max_width = max(len(lv) for lv in levels)

        R  = self.NODE_RADIUS
        H_GAP = max(R * 4, 900 // max(max_width, 1))   # horizontal gap
        V_GAP = max(120, 600 // max(depth, 1))          # vertical gap

        canvas_w = H_GAP * (max_width + 1)
        canvas_h = V_GAP * (depth + 1)

        self.canvas.configure(scrollregion=(0, 0, canvas_w+60, canvas_h+60))

        for d, nodes in enumerate(levels):
            n = len(nodes)
            total_w = (n - 1) * H_GAP
            start_x = (canvas_w - total_w) / 2
            for i, node in enumerate(nodes):
                node.x = start_x + i * H_GAP
                node.y = d * V_GAP + 60

    def _collect_levels(self, node, depth, levels):
        if len(levels) <= depth:
            levels.append([])
        levels[depth].append(node)
        for c in node.children:
            self._collect_levels(c, depth + 1, levels)

    # ── drawing ──────────────────────────────

    def _redraw(self):
        self.canvas.delete("all")
        self.node_items.clear()
        self.text_items.clear()
        self.ab_labels.clear()

        self._draw_edges(self.tree_root)
        self._draw_nodes(self.tree_root)

    def _draw_edges(self, node):
        for child in node.children:
            self.canvas.create_line(
                node.x, node.y, child.x, child.y,
                fill=PALETTE["edge"], width=2
            )
            self._draw_edges(child)

    def _draw_nodes(self, node):
        R = self.NODE_RADIUS

        oval = self.canvas.create_oval(
            node.x-R, node.y-R, node.x+R, node.y+R,
            fill=PALETTE["node_def"], outline="#ffffff", width=2
        )

        # Node label
        label = node.name
        if not node.children and node.value is not None:
            label += f"\n{node.value}"

        txt = self.canvas.create_text(
            node.x, node.y,
            text=label,
            fill="#ffffff",
            font=("Consolas", 14, "bold"),
            justify="center"
        )

        # α/β label below node
        ab = self.canvas.create_text(
            node.x, node.y + R + 18,
            text="α=-∞\nβ=+∞",
            fill=PALETTE["ab"],
            font=("Consolas", 14, "bold"),
            justify="center"
        )

        self.node_items[node] = oval
        self.text_items[node] = txt
        self.ab_labels[node]  = ab

        for c in node.children:
            self._draw_nodes(c)

    def reset_colors(self):
        for node, oval in self.node_items.items():
            self.canvas.itemconfig(oval, fill=PALETTE["node_def"])
        self._reset_ab_labels(self.tree_root)

    def _reset_ab_labels(self, node):
        if node in self.ab_labels:
            self.canvas.itemconfig(self.ab_labels[node], text="α=-∞\nβ=+∞")
        for c in node.children:
            self._reset_ab_labels(c)

    # ── canvas helpers ────────────────────────

    def _set_color(self, node, color):
        self.canvas.itemconfig(self.node_items[node], fill=color)

    def _update_ab(self, node, alpha, beta):
        a = "-∞" if alpha == -math.inf else str(alpha)
        b = "+∞" if beta  ==  math.inf else str(beta)
        self.canvas.itemconfig(
            self.ab_labels[node],
            text=f"α={a}\nβ={b}"
        )

    # ── alpha-beta event builder ──────────────

    def _mark_pruned(self, node):
        self.events.append(("prune", node))
        for c in node.children:
            self._mark_pruned(c)

    def _build_events(self, node, alpha, beta, maximizing, depth=0):
        indent = "  " * depth
        self.events.append(("visit", node, indent, "MAX" if maximizing else "MIN"))

        if not node.children:
            self.events.append(("leaf", node))
            return node.value

        if maximizing:
            value = -math.inf
            for i, child in enumerate(node.children):
                score = self._build_events(child, alpha, beta, False, depth+1)
                value = max(value, score)
                alpha = max(alpha, value)
                self.events.append(("ab", node, alpha, beta))
                if beta <= alpha:
                    for remain in node.children[i+1:]:
                        self._mark_pruned(remain)
                    break
        else:
            value = math.inf
            for i, child in enumerate(node.children):
                score = self._build_events(child, alpha, beta, True, depth+1)
                value = min(value, score)
                beta  = min(beta, value)
                self.events.append(("ab", node, alpha, beta))
                if beta <= alpha:
                    for remain in node.children[i+1:]:
                        self._mark_pruned(remain)
                    break

        node.value = value
        self.events.append(("done", node, value, "MAX" if maximizing else "MIN"))
        return value

    # ── controls ─────────────────────────────

    def prepare_search(self):
        if not self.tree_root:
            messagebox.showinfo("No tree", "Please build or load a tree first.")
            return

        self.events.clear()
        self.log.delete("1.0", tk.END)
        self.reset_colors()

        result = self._build_events(
            self.tree_root, -math.inf, math.inf, True
        )
        self.result_label.config(text=f"Optimal Value = {result}")
        self.write_log(f"{'─'*32}")
        self.write_log(f"Search prepared. {len(self.events)} steps queued.")
        self.write_log(f"Click 'Next Step' or 'Auto Run'.")

    def next_step(self):
        if not self.events:
            return
        ev   = self.events.popleft()
        kind = ev[0]

        if kind == "visit":
            _, node, indent, role = ev
            self._set_color(node, PALETTE["node_vis"])
            self.write_log(f"{indent}▶ {node.name} [{role}]")

        elif kind == "leaf":
            _, node = ev
            self._set_color(node, PALETTE["node_ok"])
            self.write_log(f"  🍃 {node.name} = {node.value}")

        elif kind == "ab":
            _, node, a, b = ev
            self._update_ab(node, a, b)
            a_s = "-∞" if a == -math.inf else str(a)
            b_s = "+∞" if b  ==  math.inf else str(b)
            self.write_log(f"  ↔ {node.name}: α={a_s}, β={b_s}")

        elif kind == "prune":
            _, node = ev
            self._set_color(node, PALETTE["node_cut"])
            self.write_log(f"  ✂ PRUNED {node.name}")

        elif kind == "done":
            _, node, value, role = ev
            self._set_color(node, PALETTE["node_ok"])
            self.write_log(f"  ✔ {node.name} [{role}] → {value}")

    def auto_run(self):
        if not self.events:
            return
        self.next_step()
        self.root.after(500, self.auto_run)


# ─────────────────────────────────────────────
#  ENTRY POINT
# ─────────────────────────────────────────────

if __name__ == "__main__":
    root_tk = tk.Tk()
    root_tk.geometry("1300x780")
    AlphaBetaGUI(root_tk)
    root_tk.mainloop()