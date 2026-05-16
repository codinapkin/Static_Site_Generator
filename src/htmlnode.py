class HTMLNode:
    def __init__(self, tag=None, value=None, children=None, props=None):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props
    
    def to_html(self):
        raise NotImplementedError
    
    def props_to_html(self):
        if self.props == None or len(self.props) == 0:
            return ""
        html = ""
        for prop in self.props:
            html += f'{prop}=\"{self.props[prop]}\" '
        return html[:-1]

    def __eq__(self, other):
        return self.tag == other.tag and self.value == other.value and self.children == other.children and self.props == other.props

    def __repr__(self):
        return f"\ntag: {self.tag}\nvalue: {self.value}\nchildren: {self.children}\nprops: {self.props}"

class LeafNode(HTMLNode):
    def __init__(self, tag, value, props=None):
        super().__init__(tag, value, None, props)
    
    def to_html(self):
        if self.value == None:
            raise ValueError
        if self.tag == None:
            return self.value
        return f"<{self.tag}{f" {self.props_to_html()}" if self.props != None else ""}>{self.value}</{self.tag}>"
    
    def __repr__(self):
        return f"\ntag: {self.tag}\nvalue: {self.value}\nprops: {self.props}"

class ParentNode(HTMLNode):
    def __init__(self, tag, children, props=None):
        super().__init__(tag, None, children, props)
    
    def to_html(self):
        if self.tag == None:
            raise ValueError
        if self.children == None:
            raise ValueError("ParentNode must have children")
        html = f"<{self.tag}>"
        for child in self.children:
            html += child.to_html()
        html += f"</{self.tag}>"
        return html
    
    def __repr__(self):
        return f"\ntag: {self.tag}\nchildren: {self.children}\nprops: {self.props}"

        