from random import shuffle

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





