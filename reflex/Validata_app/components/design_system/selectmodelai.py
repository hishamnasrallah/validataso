import reflex as rx
from typing import List, Callable, Any
import logging
from functools import wraps

def log_call(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        logging.info(f"{fn.__name__} called args={args} kwargs={kwargs}")
        return fn(*args, **kwargs)
    return wrapper

class Model(rx.Base):
    id: str
    name: str
    description: str
    tag: str
    icon: Any

def ClaudeIconBox(width=16, height=16):
    svg = '''<svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><g clip-path="url(#clip0_9187_199457)"><path d="M3.144 10.64L6.296 8.88L6.344 8.72L6.296 8.64H6.136L5.608 8.608L3.816 8.56L2.248 8.48L0.727996 8.4L0.343996 8.32L0.00799561 7.84L0.0399956 7.6L0.359996 7.392L0.823996 7.424L1.832 7.504L3.352 7.6L4.456 7.664L6.088 7.856H6.344L6.376 7.744L6.296 7.68L6.232 7.616L4.648 6.56L2.952 5.44L2.056 4.784L1.576 4.464L1.336 4.144L1.24 3.472L1.672 2.992L2.264 3.04L2.408 3.072L3 3.536L4.28 4.512L5.928 5.76L6.168 5.952L6.264 5.888L6.28 5.84L6.168 5.664L5.288 4L4.328 2.336L3.896 1.648L3.784 1.232C3.736 1.072 3.72 0.912 3.72 0.752L4.2 0.08L4.488 0L5.16 0.096L5.416 0.32L5.832 1.28L6.488 2.768L7.528 4.784L7.848 5.392L8.008 5.936L8.05599 6.096H8.168V6.016L8.248 4.864L8.408 3.472L8.568 1.68L8.616 1.168L8.872 0.56L9.352 0.24L9.768 0.416L10.088 0.88L10.04 1.168L9.864 2.4L9.448 4.336L9.208 5.648H9.352L9.512 5.472L10.168 4.608L11.272 3.232L11.752 2.672L12.328 2.08L12.696 1.792H13.384L13.88 2.544L13.656 3.328L12.952 4.224L12.36 4.976L11.512 6.112L11 7.024L11.048 7.088H11.16L13.08 6.672L14.104 6.496L15.32 6.288L15.88 6.544L15.944 6.8L15.72 7.344L14.408 7.664L12.872 7.984L10.584 8.512L10.552 8.528L10.584 8.576L11.608 8.672L12.056 8.704H13.144L15.16 8.864L15.688 9.184L15.992 9.616L15.944 9.936L15.128 10.352L14.04 10.096L11.48 9.488L10.616 9.28H10.488V9.344L11.224 10.064L12.552 11.264L14.248 12.816L14.328 13.2L14.12 13.52L13.896 13.488L12.424 12.368L11.848 11.888L10.568 10.8H10.488V10.912L10.776 11.344L12.344 13.696L12.424 14.416L12.312 14.64L11.896 14.8L11.464 14.704L10.536 13.424L9.576 11.984L8.824 10.672L8.74399 10.736L8.28 15.568L8.072 15.808L7.592 16L7.192 15.68L6.968 15.2L7.192 14.208L7.448 12.928L7.656 11.904L7.848 10.64L7.96 10.224V10.192H7.848L6.888 11.52L5.448 13.488L4.296 14.704L4.024 14.816L3.544 14.576L3.592 14.128L3.848 13.76L5.448 11.712L6.408 10.448L7.048 9.712L7.032 9.632H6.984L2.76 12.384L2.008 12.48L1.688 12.16L1.72 11.68L1.88 11.52L3.16 10.64H3.144Z" fill="#D97757"/></g><defs><clipPath id="clip0_9187_199457"><rect width="16" height="16" fill="white"/></clipPath></defs></svg>'''
    return rx.box(dangerously_set_inner_html=svg, width=width, height=height)

def ChevronBottomIconBox(width=16, height=16, color="#9999AD"):
    svg = f'''<svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M12 6L8.00003 10L4.00003 6" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'''
    return rx.box(dangerously_set_inner_html=svg, width=width, height=height)

def get_default_models() -> List[Model]:
    return [
        Model(id='1',name='Claude 3.7',description='Best for complex tasks',tag='Sonnet',icon=ClaudeIconBox()),
        Model(id='2',name='Claude 3.5',description='Balanced performance',tag='Sonnet',icon=ClaudeIconBox()),
        Model(id='3',name='Claude 3',description='Deep analysis expert',tag='Opus',icon=ClaudeIconBox()),
    ]

@log_call
def SelectModelAi(models:List[Model]=None,selected_model:int=0,is_open:bool=False,on_select:Callable[[Model],Any]=None,on_toggle:Callable[[bool],Any]=None)->rx.Component:
    models=models or get_default_models()
    def select_model(idx:int):
        logging.info(f"SelectModelAi: selected_model={idx}")
        if on_select:on_select(models[idx])
        if on_toggle:on_toggle(False)
        return rx.noop()
    def toggle_open():
        new_state=not is_open
        logging.info(f"SelectModelAi: is_open={new_state}")
        if on_toggle:on_toggle(new_state)
        return rx.noop()
    selected=models[selected_model]
    return rx.box(
        rx.box(
            selected.icon,
            rx.box(
                rx.text(
                    rx.text(selected.name,class_name="select-model-ai-name",as_="b"),
                    rx.text(f"({selected.tag})",class_name="select-model-ai-tag"),
                    class_name="text-sm"
                ),
                class_name="flex-1"
            ),
            rx.box(
                ChevronBottomIconBox(),
                class_name=f"select-model-ai-chevron transition-transform duration-300 {'rotate-180' if is_open else ''}"
            ),
            class_name="flex items-center gap-2 select-model-ai-selected py-1.5 px-2",
            on_click=toggle_open
        ),
        rx.cond(
            is_open,
            rx.box(
                *[ModelItem(model,lambda idx=i:select_model(idx),i) for i,model in enumerate(models)],
                class_name="select-model-ai-options absolute p-1 block",
                style={"top":"calc(100% + 6px)","width":"300px"}
            ),
            rx.box(class_name="select-model-ai-options absolute p-1 hidden")
        ),
        class_name="relative select-model-ai"
    )

@log_call
def ModelItem(model:Model,setSelectedModel:Callable[[int],Any],index:int)->rx.Component:
    return rx.box(
        model.icon,
        rx.box(
            rx.text(
                rx.text(model.name,class_name="select-model-ai-name",as_="b"),
                rx.text(f"({model.tag})",class_name="select-model-ai-tag"),
                class_name="text-sm"
            ),
            rx.text(model.description,class_name="text-xs text-gray-600"),
            class_name="flex-1"
        ),
        class_name="flex items-center gap-2 py-1.5 px-2",
        on_click=lambda: setSelectedModel(index)
    ) 