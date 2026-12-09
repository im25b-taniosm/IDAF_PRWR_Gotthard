import typing

class saved_text_collection_structure(typing.TypedDict):
    # custom_id:str
    func_name:str
    collection_name:str
    params:dict[str,typing.Any]

# DbDataStructure: typing.TypeAlias = dict[str,dict[str,dict[str,str]]]
#                                       {tab}  {section}  {id} text
class DataFieldStructure(typing.TypedDict):
    id:str
    text:'str|list[DataFieldStructure]'

class SectionDataStructure(typing.TypedDict):
    section:str
    fields:list[DataFieldStructure]

class TabDataStructure(typing.TypedDict):
    tab:str
    sections:list[SectionDataStructure]

