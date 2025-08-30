import pyjavaproperties
def read_properties(file_path):
    props=pyjavaproperties.Properties()
    with open(file_path,'r')as f:
        props.load(f)
    return props