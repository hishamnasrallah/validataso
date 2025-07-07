import reflex as rx
from typing import Optional, Any

def Avatar(
    src: Optional[str] = None,
    fallback: Optional[Any] = None,
    class_name: str = "",
    size: str = "md",
    alt: str = "Avatar",
    **kwargs
) -> rx.Component:
    size_classes = {
        "xs": "w-6 h-6 text-xs avatar-sm",
        "sm": "w-8 h-8 text-sm avatar-sm",
        "md": "w-10 h-10 text-base avatar-md",
        "lg": "w-12 h-12 text-lg avatar-lg",
        "xl": "w-16 h-16 text-xl avatar-xl",
    }
    avatar_classes = f"avatar rounded-full overflow-hidden bg-gray-200 flex items-center justify-center {size_classes.get(size, size_classes['md'])} {class_name}".strip()
    if src:
        content = rx.image(src=src, alt=alt, class_name="object-cover w-full h-full")
    elif fallback:
        content = rx.box(fallback, class_name="avatar-fallback text-gray-600 font-semibold")
    else:
        content = rx.box("", class_name="avatar-fallback bg-gray-300")
    return rx.box(content, class_name=avatar_classes, **kwargs) 