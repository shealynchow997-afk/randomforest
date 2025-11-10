import pandas as pd
import math

def entropy(class_counts, total):
    if total == 0:
        return 0
    entropy_val = 0.0
    for count in class_counts:
        if count == 0:
            continue
        p = count / total
        entropy_val -= p * math.log2(p)
    return entropy_val

def information_gain(dataTable, attribute, classAttributeName, classLabels):
    total_entropy = 0.0
    total_count = len(dataTable)
    
    class_counts = []
    for label in classLabels:
        count = len(dataTable[dataTable[classAttributeName] == label])
        class_counts.append(count)
    total_entropy = entropy(class_counts, total_count)
    
    attribute_values = dataTable[attribute].unique()
    weighted_entropy = 0.0
    for value in attribute_values:
        subset = dataTable[dataTable[attribute] == value]
        subset_total = len(subset)
        if subset_total == 0:
            continue
        subset_class_counts = []
        for label in classLabels:
            count = len(subset[subset[classAttributeName] == label])
            subset_class_counts.append(count)
        weighted_entropy += (subset_total / total_count) * entropy(subset_class_counts, subset_total)
    
    info_gain = total_entropy - weighted_entropy
    return info_gain

def best_split_attribute(dataTable, classAttributeName, classLabels):
    attributes = list(dataTable.columns)
    attributes.remove(classAttributeName)
    
    best_gain = -1
    best_attribute = None
    
    for attr in attributes:
        gain = information_gain(dataTable, attr, classAttributeName, classLabels)
        if gain > best_gain:
            best_gain = gain
            best_attribute = attr
    
    return best_attribute

pd.data = {
    'Home Owner': ['yes', 'no', 'no', 'yes', 'no', 'no', 'yes', 'no'],
    'Marital Status': ['divorced', 'married', 'single', 'married', 'single', 'single', 'married', 'married'],
    'Annual Income': ['high', 'medium', 'low', 'high', 'medium', 'low', 'low', 'low'],
    'Defaulted': ['yes', 'no', 'no', 'no', 'yes', 'dubious', 'no', 'yes']
}
df = pd.DataFrame(pd.data)
class_attr = 'Defaulted'
labels = ['no', 'dubious', 'yes']

print(best_split_attribute(df, class_attr, labels))
