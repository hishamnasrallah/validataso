"""Button component from design system."""

import reflex as rx
from enum import Enum
from typing import Optional, Any


class ButtonSize(str, Enum):
    """Button size variants."""
    XS = "xs"
    S = "s" 
    SM = "sm"
    MD = "md"
    XL = "xl"


class ButtonVariant(str, Enum):
    """Button variant styles."""
    PRIMARY_GLOW = "primary-glow"
    PRIMARY = "primary"
    PRIMARY_BLUE = "primary-blue"
    SECONDARY_BLUE = "secondary-blue"
    SECONDARY_OUTLINE = "secondary-outline"
    SECONDARY_GRAY = "secondary-gray"
    TERTIARY = "tertiary"
    TERTIARY_OUTLINE = "tertiary-outline"
    TERTIARY_BLUE = "tertiary-blue"
    LINK_GRAY = "link-gray"
    LINK_COLOR = "link-color"


def get_size_classes(size: ButtonSize) -> str:
    """Get CSS classes for button size."""
    size_classes = {
        ButtonSize.XS: "h-[22px] rounded-lg px-1.5 text-xs btn-xs",
        ButtonSize.S: "h-[28px] rounded-lg px-1.5 text-sm btn-s", 
        ButtonSize.SM: "h-[32px] rounded-[10px] px-2 text-sm btn-sm",
        ButtonSize.MD: "h-[36px] rounded-xl px-[12px] text-sm btn-md",
        ButtonSize.XL: "h-[44px] rounded-xl px-[16px] text-base btn-xl",
    }
    return size_classes.get(size, size_classes[ButtonSize.SM])


def get_variant_classes(variant: ButtonVariant) -> str:
    """Get CSS classes for button variant."""
    variant_classes = {
        ButtonVariant.PRIMARY_GLOW: "bg-[#060510] btn-primary-glow",
        ButtonVariant.PRIMARY: "bg-[#060510] btn-primary",
        ButtonVariant.PRIMARY_BLUE: "bg-[#155DFC] btn-primary-blue",
        ButtonVariant.SECONDARY_BLUE: "bg-[#eff6ff] text-[#1447E6] btn-secondary-blue",
        ButtonVariant.SECONDARY_OUTLINE: "bg-[#ffffff] border-color-[#DFE1E6] text-[#060510] btn-secondary-outline",
        ButtonVariant.SECONDARY_GRAY: "bg-[rgba(6,5,16,0.03)] text-[#060510] btn-secondary-gray",
        ButtonVariant.TERTIARY: "bg-[#ffffff] text-[#060510] btn-tertiary",
        ButtonVariant.TERTIARY_OUTLINE: "text-[#060510] btn-tertiary-outline",
        ButtonVariant.TERTIARY_BLUE: "text-[#1447E6] btn-tertiary-blue",
        ButtonVariant.LINK_GRAY: "text-[#060510] btn-link-gray",
        ButtonVariant.LINK_COLOR: "text-[#1447E6] btn-link-color",
    }
    return variant_classes.get(variant, variant_classes[ButtonVariant.PRIMARY])


def get_text_color(variant: ButtonVariant, destructive: bool = False) -> str:
    """Get text color for button variant."""
    if destructive:
        return "#ffffff"
    
    text_colors = {
        ButtonVariant.PRIMARY_GLOW: "#ffffff",
        ButtonVariant.PRIMARY: "#ffffff",
        ButtonVariant.PRIMARY_BLUE: "#ffffff",
        ButtonVariant.SECONDARY_BLUE: "#1447E6",
        ButtonVariant.SECONDARY_OUTLINE: "#060510",
        ButtonVariant.SECONDARY_GRAY: "#060510",
        ButtonVariant.TERTIARY: "#060510",
        ButtonVariant.TERTIARY_OUTLINE: "#060510",
        ButtonVariant.TERTIARY_BLUE: "#1447E6",
        ButtonVariant.LINK_GRAY: "#060510",
        ButtonVariant.LINK_COLOR: "#1447E6",
    }
    return text_colors.get(variant, "#ffffff")


def get_icon_color(variant: ButtonVariant, destructive: bool = False) -> str:
    """Get icon color for button variant."""
    if destructive:
        return "#ffffff"
    
    icon_colors = {
        ButtonVariant.SECONDARY_OUTLINE: "#a4a4b6",
    }
    return icon_colors.get(variant, get_text_color(variant))


def Button(
    children: Any,
    size: ButtonSize = ButtonSize.SM,
    variant: ButtonVariant = ButtonVariant.PRIMARY,
    left_icon: Optional[Any] = None,
    right_icon: Optional[Any] = None,
    on_click: Optional[Any] = None,
    class_name: str = "",
    disabled: bool = False,
    destructive: bool = False,
    **kwargs
) -> rx.Component:
    """Button component from design system.
    
    Args:
        children: Button content
        size: Button size variant
        variant: Button style variant
        left_icon: Icon to display on the left
        right_icon: Icon to display on the right
        on_click: Click handler
        class_name: Additional CSS classes
        disabled: Whether button is disabled
        destructive: Whether button has destructive styling
        **kwargs: Additional props passed to button element
    
    Returns:
        Reflex button component
    """
    base_classes = "btn inline-flex items-center gap-1"
    size_classes = get_size_classes(size)
    variant_classes = get_variant_classes(variant)
    
    if destructive:
        variant_classes += " btn-destructive"
    
    # Use rx.cond for conditional logic with Vars
    disabled_class = rx.cond(disabled, " opacity-30", "")
    base_classes += disabled_class
    
    all_classes = f"{base_classes} {size_classes} {variant_classes} {class_name}".strip()
    
    text_color = get_text_color(variant, destructive)
    icon_color = get_icon_color(variant, destructive)
    
    button_content = []
    
    if left_icon:
        button_content.append(
            rx.box(
                left_icon,
                class_name="aspect-square btn-icon",
                style={"color": icon_color}
            )
        )
    
    button_content.append(
        rx.text(
            children,
            class_name="font-medium btn-text",
            style={"color": text_color}
        )
    )
    
    if right_icon:
        button_content.append(
            rx.box(
                right_icon,
                class_name="aspect-square btn-icon",
                style={"color": icon_color}
            )
        )
    
    return rx.button(
        *button_content,
        on_click=on_click,
        disabled=disabled,
        class_name=all_classes,
        **kwargs
    ) 