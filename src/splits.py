from textnode import TextNode, TextType
import re

def split_nodes_delimiter(old_nodes, delimiter, text_type):
    nodes = old_nodes.copy()
    delim = delimiter
    tt = text_type
    new_nodes = []
    
    for node in nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue
        text = node.text
        split_text = text.split(delim)

        if len(split_text) % 2 == 0:
            raise Exception("No closing delimiter, invalid markup syntax")

        for i in range(len(split_text)):
            if i % 2 != 0:
                new_nodes.append(TextNode(split_text[i], tt))
            else:
                new_nodes.append(TextNode(split_text[i], TextType.TEXT))
        
    return new_nodes

def extract_markdown_images(text):
    return re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", text)

def extract_markdown_links(text):
    return re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", text)

def split_nodes_image(old_nodes):
    nodes = old_nodes.copy()
    new_nodes = []

    for node in nodes:
        text = node.text

        # find all image in markdown format and add to to dict
        image_tuples = extract_markdown_images(text)
        if len(image_tuples) == 0:
            new_nodes.append(node)
        dict_list = []
        for tup in image_tuples:
            image_dict = {"image_link": tup[1], "image_alt": tup[0]}
            dict_list.append(image_dict)

        # find all text only parts of the nodes and put in a list
        sections = []
        list_of_text = []
        for d in dict_list:
            sections = text.split(f"![{d["image_alt"]}]({d["image_link"]})", 1)
            if len(sections) != 0:
                for s in sections:
                    sub_sections = s.split(f"![{d["image_alt"]}]({d["image_link"]})", 1)
                    for sub in sub_sections:
                        if sub != "":
                            list_of_text.append(sub)
            

        # put all split sections into one dict with their keys the numbered sequence order in the original text
        num_ordered_dict = {}
        for t in list_of_text:
            num_ordered_dict[text.find(t)] = t
        for l in dict_list:
            num_ordered_dict[text.find(l["image_alt"])] = l

        # go through combined split sections in sorted order and add them to the new_nodes list
        for key in sorted(list(num_ordered_dict)):
            if type(num_ordered_dict[key]) == dict:
                new_nodes.append(TextNode(num_ordered_dict[key]["image_alt"], TextType.IMAGE, num_ordered_dict[key]["image_link"]))
            else:
                new_nodes.append(TextNode(num_ordered_dict[key], TextType.TEXT))
    
    return new_nodes

def split_nodes_link(old_nodes):
    nodes = old_nodes.copy()
    new_nodes = []

    for node in nodes:
        text = node.text

        # find all image in markdown format and add to to dict
        link_tuples = extract_markdown_links(text)
        if len(link_tuples) == 0:
            new_nodes.append(node)
        dict_list = []
        for tup in link_tuples:
            image_dict = {"link_link": tup[1], "link_alt": tup[0]}
            dict_list.append(image_dict)

        # find all text only parts of the nodes and put in a list
        sections = []
        list_of_text = []
        for d in dict_list:
            sections = text.split(f"[{d["link_alt"]}]({d["link_link"]})", 1)
            if len(sections) != 0:
                for s in sections:
                    sub_sections = s.split(f"[{d["link_alt"]}]({d["link_link"]})", 1)
                    for sub in sub_sections:
                        if sub != "":
                            list_of_text.append(sub)

        # put all split sections into one dict with their keys the numbered sequence order in the original text
        num_ordered_dict = {}
        for t in list_of_text:
            num_ordered_dict[text.find(t)] = t
        for l in dict_list:
            num_ordered_dict[text.find(l["link_alt"])] = l

        # go through combined split sections in sorted order and add them to the new_nodes list
        for key in sorted(list(num_ordered_dict)):
            if type(num_ordered_dict[key]) == dict:
                new_nodes.append(TextNode(num_ordered_dict[key]["link_alt"], TextType.LINK, num_ordered_dict[key]["link_link"]))
            else:
                new_nodes.append(TextNode(num_ordered_dict[key], TextType.TEXT))

    return new_nodes