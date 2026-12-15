from random import shuffle
import matplotlib.pyplot as plt

# Ταξινόμηση με συγχώνευση (merge sort), αναδρομικά.

def fusion(lefthalf, righthalf):
    i = 0
    j = 0
    k = 0
    fusionlist = (len(lefthalf) + len(righthalf)) * [0]
    while i < len(lefthalf) and j < len(righthalf):
        if lefthalf[i] < righthalf[j]:
            fusionlist[k] = lefthalf[i]
            i += 1
        else:
            fusionlist[k] = righthalf[j]
            j += 1
        k += 1

    while i < len(lefthalf):
        fusionlist[k] = lefthalf[i]
        i += 1
        k += 1

    while j < len(righthalf):
        fusionlist[k] = righthalf[j]
        j += 1
        k += 1
    return fusionlist


def merge_sort(alist):
    if len(alist) > 1:
        mid = len(alist) // 2
        lefthalf = alist[:mid]
        righthalf = alist[mid:]
        lefthalf = merge_sort(lefthalf)
        righthalf = merge_sort(righthalf)
        return fusion(lefthalf, righthalf)
    else:
        return alist


alist = list(range(100))
shuffle(alist)
print(alist)
orderedlist = merge_sort(alist)
print(orderedlist)


# Οπτικοποίηση της ροής του αλγορίθμου σε μια μικρή λίστα.
# Η merge_sort_trace κάνει ό,τι και η merge_sort, αλλά τυπώνει κάθε βήμα.
# Κάθε επίπεδο εσοχής αντιστοιχεί σε ένα επίπεδο της αναδρομής.

def merge_sort_trace(alist, depth=0):
    indent = "    " * depth
    if len(alist) > 1:
        mid = len(alist) // 2
        lefthalf = alist[:mid]
        righthalf = alist[mid:]
        print(indent + "διαίρεση:  ", alist, "->", lefthalf, righthalf)
        lefthalf = merge_sort_trace(lefthalf, depth + 1)
        righthalf = merge_sort_trace(righthalf, depth + 1)
        result = fusion(lefthalf, righthalf)
        print(indent + "συγχώνευση:", lefthalf, righthalf, "->", result)
        return result
    else:
        print(indent + "βάση:      ", alist)
        return alist


print()
print("Η ροή του αλγορίθμου:")
merge_sort_trace([38, 27, 43, 3, 9, 82, 10, 5])





















# Γραφική οπτικοποίηση με matplotlib.
# Πρώτα καταγράφουμε κάθε αναδρομική κλήση και μετά τη σχεδιάζουμε:
# στο πάνω μέρος οι διαιρέσεις (μπλε), στη μέση οι λίστες ενός στοιχείου
# (κίτρινο), στο κάτω μέρος οι συγχωνεύσεις (πράσινο).
# Οι κόκκινοι αριθμοί δείχνουν τη σειρά των βημάτων: είναι η ίδια
# με τη σειρά των γραμμών που τυπώνει η merge_sort_trace.

def record_steps(alist, nodes, counter, depth=0, parent=None):
    node = {"values": alist, "depth": depth, "parent": parent}
    nodes.append(node)
    counter[0] += 1
    node["split_step"] = counter[0]
    if len(alist) > 1:
        mid = len(alist) // 2
        lefthalf = record_steps(alist[:mid], nodes, counter, depth + 1, node)
        righthalf = record_steps(alist[mid:], nodes, counter, depth + 1, node)
        node["result"] = fusion(lefthalf, righthalf)
        counter[0] += 1
        node["merge_step"] = counter[0]
    else:
        node["result"] = alist
    return node["result"]


def draw_box(ax, values, x, y, color, step):
    # Σχεδιάζει μια λίστα ως σειρά από κελιά, με τον αριθμό του βήματος αριστερά.
    for i in range(len(values)):
        ax.add_patch(plt.Rectangle((x + i, y), 1, 1, facecolor=color, edgecolor="black"))
        ax.text(x + i + 0.5, y + 0.5, str(values[i]), ha="center", va="center", fontsize=12)
    ax.text(x - 0.1, y + 0.5, str(step), ha="right", va="center", fontsize=10,
            color="red", fontweight="bold")


def draw_merge_sort(alist):
    nodes = []
    record_steps(alist, nodes, [0])
    height = max(node["depth"] for node in nodes)
    spacing = 2  # απόσταση ανάμεσα στις γραμμές του σχήματος

    # Σε ποια γραμμή μπαίνει κάθε κουτί: οι λίστες ενός στοιχείου όλες στη μεσαία.
    rows = {}
    for node in nodes:
        if len(node["values"]) == 1:
            row = height
        else:
            row = node["depth"]
        rows.setdefault(row, []).append(node)
        node["y"] = -row * spacing
        node["merge_y"] = -(2 * height - node["depth"]) * spacing

    # Τα κουτιά κάθε γραμμής μπαίνουν από αριστερά προς τα δεξιά, κεντραρισμένα.
    for row_nodes in rows.values():
        width = sum(len(node["values"]) for node in row_nodes) + len(row_nodes) - 1
        x = -width / 2
        for node in row_nodes:
            node["x"] = x
            x += len(node["values"]) + 1

    fig, ax = plt.subplots(figsize=(13, 8))
    arrow = dict(arrowstyle="->", color="gray")
    for node in nodes:
        n = len(node["values"])
        center = node["x"] + n / 2
        if n == 1:
            draw_box(ax, node["values"], node["x"], node["y"], "khaki", node["split_step"])
            out_y = node["y"]
        else:
            draw_box(ax, node["values"], node["x"], node["y"], "lightblue", node["split_step"])
            draw_box(ax, node["result"], node["x"], node["merge_y"], "lightgreen", node["merge_step"])
            out_y = node["merge_y"]
        parent = node["parent"]
        if parent is not None:
            parent_center = parent["x"] + len(parent["values"]) / 2
            # βέλος διαίρεσης: από τον γονέα προς το παιδί
            ax.annotate("", xy=(center, node["y"] + 1), xytext=(parent_center, parent["y"]),
                        arrowprops=arrow)
            # βέλος συγχώνευσης: από το παιδί προς το αποτέλεσμα του γονέα
            ax.annotate("", xy=(parent_center, parent["merge_y"] + 1), xytext=(center, out_y),
                        arrowprops=arrow)

    xmin = min(node["x"] for node in nodes) - 1
    xmax = max(node["x"] + len(node["values"]) for node in nodes) + 0.5
    ax.set_xlim(xmin, xmax)
    ax.set_ylim(-2 * height * spacing - 0.5, 1.5)
    ax.axis("off")
    ax.set_title("Ταξινόμηση με συγχώνευση: διαίρεση (μπλε), βάση (κίτρινο), συγχώνευση (πράσινο)")


draw_merge_sort([38, 27, 43, 3, 9, 82, 10, 5])
plt.show()





