import reflex as rx
from typing import Any
from functools import wraps

def log_call(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        print(f"\033[92mCalling {f.__name__} with args={args}, kwargs={kwargs}\033[0m")
        result = f(*args, **kwargs)
        print(f"\033[94m{f.__name__} returned {result}\033[0m")
        return result
    return wrapper

class CheckIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M11.8334 4.33334L6.50002 11.6667L4.16669 8.33334" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(
            dangerously_set_inner_html=svg_html,
            **props
        )

class UserIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M13.3333 14.0006C13.3333 13.0702 13.3333 12.6051 13.2185 12.2266C12.96 11.3743 12.293 10.7073 11.4407 10.4488C11.0622 10.334 10.5971 10.334 9.66667 10.334H6.33334C5.40297 10.334 4.93777 10.334 4.55925 10.4488C3.70697 10.7073 3.04003 11.3743 2.7815 12.2266C2.66667 12.6051 2.66667 13.0702 2.66667 14.0006M11 5.00064C11 6.65749 9.65687 8.00064 8.00001 8.00064C6.34315 8.00064 5.00001 6.65749 5.00001 5.00064C5.00001 3.34379 6.34315 2.00064 8.00001 2.00064C9.65687 2.00064 11 3.34379 11 5.00064Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(
            dangerously_set_inner_html=svg_html,
            **props
        )

class PlusIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 3.33331V12.6666M3.33331 8H12.6666" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class CloseIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M12 4L4 12M4 4L12 12" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class SearchIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M11.5 11.5L15 15M13 8C13 10.7614 10.7614 13 8 13C5.23858 13 3 10.7614 3 8C3 5.23858 5.23858 3 8 3C10.7614 3 13 5.23858 13 8Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class SettingsIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 10.6667C9.47276 10.6667 10.6667 9.47276 10.6667 8C10.6667 6.52724 9.47276 5.33334 8 5.33334C6.52724 5.33334 5.33334 6.52724 5.33334 8C5.33334 9.47276 6.52724 10.6667 8 10.6667Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class LockIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M4 7V5.33333C4 3.49238 5.49238 2 7.33333 2C9.17429 2 10.6667 3.49238 10.6667 5.33333V7M3.33333 7H11.3333C12.0697 7 12.6667 7.59695 12.6667 8.33333V12C12.6667 12.7364 12.0697 13.3333 11.3333 13.3333H3.33333C2.59695 13.3333 2 12.7364 2 12V8.33333C2 7.59695 2.59695 7 3.33333 7Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class EyeIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 11.3333C10.5773 11.3333 12.6667 9.244 12.6667 8C12.6667 6.756 10.5773 4.66667 8 4.66667C5.42267 4.66667 3.33334 6.756 3.33334 8C3.33334 9.244 5.42267 11.3333 8 11.3333Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class EyeHiddenIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M2 2L14 14" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class CopyIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M4 4H12V12H4V4Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class DownloadIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2V10M8 10L5 7M8 10L11 7M2 14H14" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class AlertIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/><path d="M8 6V8" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/><path d="M8 10H8.00667" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(
            dangerously_set_inner_html=svg_html,
            **props
        )

class InfoFillIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" xmlns="http://www.w3.org/2000/svg"><path d="M8 1.33333C4.318 1.33333 1.33333 4.318 1.33333 8C1.33333 11.682 4.318 14.6667 8 14.6667C11.682 14.6667 14.6667 11.682 14.6667 8C14.6667 4.318 11.682 1.33333 8 1.33333ZM8 12C7.63181 12 7.33333 11.7015 7.33333 11.3333C7.33333 10.9651 7.63181 10.6667 8 10.6667C8.36819 10.6667 8.66667 10.9651 8.66667 11.3333C8.66667 11.7015 8.36819 12 8 12ZM8.66667 9.33333H7.33333V6.66667H8.66667V9.33333Z" fill="{color}"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class WarningFillIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" xmlns="http://www.w3.org/2000/svg"><path d="M8 1.33333L15.3333 14.6667H0.666667L8 1.33333ZM8 10.6667V12M8 8V9.33333" fill="{color}"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class TriangleErrorDefaultIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 3.33333L14.6667 14.6667H1.33333L8 3.33333ZM8 10.6667V12M8 8V9.33333" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class ChevronLeftIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M10 12L6 8L10 4" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class ChevronRightIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M6 4L10 8L6 12" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class ChevronTopIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M4 10L8 6L12 10" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class ChevronBottomIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M4 6L8 10L12 6" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class MessageIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M2 2H14V14H2V2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class RefreshIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M2 8C2 4.68629 4.68629 2 8 2C10.2091 2 12.2091 3.34315 13.0711 5.34315M14 2V5.5C14 5.77614 13.7761 6 13.5 6H10M14 8C14 11.3137 11.3137 14 8 14C5.79086 14 3.79086 12.6569 2.92893 10.6569M2 14V10.5C2 10.2239 2.22386 10 2.5 10H6" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class PublishIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 12V4M8 4L4 8M8 4L12 8" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class LinkIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M7 9L9 7M6 6L4.5 7.5C3.67157 8.32843 3.67157 9.67157 4.5 10.5C5.32843 11.3284 6.67157 11.3284 7.5 10.5L9 9M10 10L11.5 8.5C12.3284 7.67157 12.3284 6.32843 11.5 5.5C10.6716 4.67157 9.32843 4.67157 8.5 5.5L7 7" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class Link2Icon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M10 6H6C4.89543 6 4 6.89543 4 8C4 9.10457 4.89543 10 6 10H10C11.1046 10 12 9.10457 12 8C12 6.89543 11.1046 6 10 6Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/><path d="M8 4V12" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class Link3Icon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M6 6H10C11.1046 6 12 6.89543 12 8C12 9.10457 11.1046 10 10 10H6C4.89543 10 4 9.10457 4 8C4 6.89543 4.89543 6 6 6Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/><path d="M8 4V12" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class File2Icon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M14 2H6L4 4V14H12L14 12V2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class File3Icon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M12 2H6L4 4V14H12L14 12V4L12 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class ChartIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M3 13V9M7 13V5M11 13V7M15 13V3" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class BookIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M2 2H14V14H2V2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class CloudIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M5 13H11C12.1046 13 13 12.1046 13 11C13 9.89543 12.1046 9 11 9H5C3.89543 9 3 9.89543 3 11C3 12.1046 3.89543 13 5 13Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class CloudOffIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M5 13H11C12.1046 13 13 12.1046 13 11C13 9.89543 12.1046 9 11 9H5C3.89543 9 3 9.89543 3 11C3 12.1046 3.89543 13 5 13ZM2 2L14 14" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class WorldIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class GoogleIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class HelpIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class LogoutIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class UserAddIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class UsersIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class PlansIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class UpgradeIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class TerminateIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class TimeRefreshIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M15.1333 7.66731L13.8003 9.00064L12.4667 7.66731M13.9634 8.66731C13.9876 8.44844 14 8.22597 14 8.00064C14 4.68693 11.3137 2.00064 8 2.00064C4.68629 2.00064 2 4.68693 2 8.00064C2 11.3144 4.68629 14.0006 8 14.0006C9.88487 14.0006 11.5667 13.1315 12.6667 11.7722M8 4.66731V8.00064L10 9.33397" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class TranslateIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 14" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8.60865 10.334H13.3913M8.60865 10.334L7.33331 13.0006M8.60865 10.334L10.5188 6.33997C10.6728 6.01817 10.7497 5.85724 10.855 5.80637C10.9466 5.76217 11.0534 5.76217 11.1449 5.80637C11.2502 5.85724 11.3272 6.01817 11.4811 6.33997L13.3913 10.334M13.3913 10.334L14.6666 13.0006M1.33331 2.33397H5.33331M5.33331 2.33397H7.66665M5.33331 2.33397V1.00064M7.66665 2.33397H9.33331M7.66665 2.33397C7.33591 4.3055 6.56837 6.09144 5.44368 7.59024M5.44368 7.59024C5.84175 7.89537 6.25829 8.15051 6.66665 8.33397M5.44368 7.59024C4.54199 6.89917 3.73515 5.95171 3.33331 5.00064M5.44368 7.59024C4.37389 9.01591 2.98093 10.1818 1.33331 11.0006" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class CameraIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class DateIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class DotsHorizontalIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M3 8C3 8.55228 3.44772 9 4 9C4.55228 9 5 8.55228 5 8C5 7.44772 4.55228 7 4 7C3.44772 7 3 7.44772 3 8Z" fill="{color}"/><path d="M7 8C7 8.55228 7.44772 9 8 9C8.55228 9 9 8.55228 9 8C9 7.44772 8.55228 7 8 7C7.44772 7 7 7.44772 7 8Z" fill="{color}"/><path d="M11 8C11 8.55228 11.4477 9 12 9C12.5523 9 13 8.55228 13 8C13 7.44772 12.5523 7 12 7C11.4477 7 11 7.44772 11 8Z" fill="{color}"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class EnterIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M10 4L6 8L10 12" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class EnterReverseIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M6 4L10 8L6 12" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class ColorsIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class LayersIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2L14 6L8 10L2 6L8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/><path d="M2 10L8 14L14 10" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class BoltIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2L3 8H8L8 14L13 8H8V2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class ArtIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M2 11L8 5L14 11" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/><path d="M8 5V13" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class EmojiIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/><path d="M6 6.5C6 6.22386 6.22386 6 6.5 6C6.77614 6 7 6.22386 7 6.5C7 6.77614 6.77614 7 6.5 7C6.22386 7 6 6.77614 6 6.5Z" fill="{color}"/><path d="M9 6.5C9 6.22386 9.22386 6 9.5 6C9.77614 6 10 6.22386 10 6.5C10 6.77614 9.77614 7 9.5 7C9.22386 7 9 6.77614 9 6.5Z" fill="{color}"/><path d="M5.5 10C5.5 10 6.5 11 8 11C9.5 11 10.5 10 10.5 10" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class AdjustIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/><path d="M8 5C9.10457 5 10 5.89543 10 7V9C10 10.1046 9.10457 11 8 11C6.89543 11 6 10.1046 6 9V7C6 5.89543 6.89543 5 8 5Z" fill="{color}"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class ItalicIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M10 4L6 12" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/><path d="M7 4H11" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/><path d="M5 12H9" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class UnderlineIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M6 3V8C6 9.10457 6.89543 10 8 10C9.10457 10 10 9.10457 10 8V3" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/><path d="M5 13H11" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class StrikethroughIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M7 4C7 3.44772 7.44772 3 8 3C8.55228 3 9 3.44772 9 4C9 4.55228 8.55228 5 8 5C7.44772 5 7 4.55228 7 4Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/><path d="M3 8H13" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/><path d="M8 10C8.55228 10 9 10.4477 9 11C9 11.5523 8.55228 12 8 12C7.44772 12 7 11.5523 7 11C7 10.4477 7.44772 10 8 10Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class RemoveFormatIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M4 4L12 12" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/><path d="M12 4L4 12" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class AcceptIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/><path d="M6 8L7.33333 9.33333L10 6.66667" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(
            dangerously_set_inner_html=svg_html,
            **props
        )

class DeclineIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/><path d="M6 6L10 10" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/><path d="M10 6L6 10" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class ArrowBottomIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 3V13" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/><path d="M4 9L8 13L12 9" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class AttachDocumentIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M9 2H4C3.44772 2 3 2.44772 3 3V13C3 13.5523 3.44772 14 4 14H12C12.5523 14 13 13.5523 13 13V6L9 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/><path d="M9 2V6H13" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class AttachmentIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M11 6L6 11C5.44772 11 5 10.5523 5 10C5 9.44772 5.44772 9 6 9L10 5C10.5523 5 11 5.44772 11 6C11 6.55228 10.5523 7 10 7L7 10" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class ChevronSelectorVerticalIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M6 5L8 3L10 5" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/><path d="M6 11L8 13L10 11" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class ChipIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M5 2V4M11 2V4M5 12V14M11 12V14M2 5H4M2 11H4M12 5H14M12 11H14" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/><path d="M6 4H10C10.5523 4 11 4.44772 11 5V11C11 11.5523 10.5523 12 10 12H6C5.44772 12 5 11.5523 5 11V5C5 4.44772 5.44772 4 6 4Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class DocumentChartIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class InfoNeutralIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class LikeFillIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class LikeOutlineIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class DislikeFillIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class DislikeOutlineIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8 C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class Check2Icon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M13.3333 4L6 11.3333L2.66667 8" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class VectorIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class Vector1Icon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class Vector2Icon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class Vector3Icon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class Vector4Icon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class Vector5Icon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class Vector6Icon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class Vector7Icon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class Vector8Icon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class Vector9Icon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class Vector10Icon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class Vector11Icon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class Vector20Icon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class Vector21Icon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class Vector22Icon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class Vector23Icon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class Vector24Icon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class Vector25Icon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class Vector26Icon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class Vector27Icon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class Vector28Icon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class Vector31Icon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class Vector32Icon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class LoadingBlueIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class LoadingDarkIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class LoadingLightIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class ChatMaxIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class ChatMaxHoverIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class ChatMinIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class ChatMinHoverIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class SidebarMaxIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class SidebarMaxHoverIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class SidebarMinIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class SidebarMinHoverIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class Thinking1Icon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class Thinking2Icon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class ValidataIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class TriangleErrorOutlineIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class WarningOutlineIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class AiIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class DevIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class ConnectionIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class Connection2Icon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C10.2091 2 12 3.79086 12 6C12 8.20914 10.2091 10 8 10C5.79086 10 4 8.20914 4 6C4 3.79086 5.79086 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/><path d="M2 14C2 11.7909 3.79086 10 6 10H10C12.2091 10 14 11.7909 14 14" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class RequirementIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class HandEmojiIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class MetaIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class ClaudeIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class GeminiIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class GrokIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class DeepSeekIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class MistralIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        svg_html = f'<svg width="{width}" height="{height}" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="{color}" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        return rx.box(dangerously_set_inner_html=svg_html, **props)

class ChatGptIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        return rx.html(
            'svg',
            [rx.html('path', d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z", stroke=color, stroke_width="1.33333", stroke_linecap="round", stroke_linejoin="round")],
            width=width, height=height, viewBox="0 0 16 16", fill="none", xmlns="http://www.w3.org/2000/svg", **props
        )

class MailchimpIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        return rx.html(
            'svg',
            [rx.html('path', d="M8 2C10.2091 2 12 3.79086 12 6C12 8.20914 10.2091 10 8 10C5.79086 10 4 8.20914 4 6C4 3.79086 5.79086 2 8 2Z", stroke=color, stroke_width="1.33333", stroke_linecap="round", stroke_linejoin="round")],
            [rx.html('path', d="M2 14C2 11.7909 3.79086 10 6 10H10C12.2091 10 14 11.7909 14 14", stroke=color, stroke_width="1.33333", stroke_linecap="round", stroke_linejoin="round")],
            width=width, height=height, viewBox="0 0 16 16", fill="none", xmlns="http://www.w3.org/2000/svg", **props
        )

class MessageDoneIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        return rx.html(
            'svg',
            [rx.html('path', d="M2 2H14V14H2V2Z", stroke=color, stroke_width="1.33333", stroke_linecap="round", stroke_linejoin="round")],
            [rx.html('path', d="M6 8L8 10L10 6", stroke=color, stroke_width="1.33333", stroke_linecap="round", stroke_linejoin="round")],
            width=width, height=height, viewBox="0 0 16 16", fill="none", xmlns="http://www.w3.org/2000/svg", **props
        )

class MicrosoftTeamsIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        return rx.html(
            'svg',
            [rx.html('path', d="M8 2C10.2091 2 12 3.79086 12 6C12 8.20914 10.2091 10 8 10C5.79086 10 4 8.20914 4 6C4 3.79086 5.79086 2 8 2Z", stroke=color, stroke_width="1.33333", stroke_linecap="round", stroke_linejoin="round")],
            [rx.html('path', d="M2 14C2 11.7909 3.79086 10 6 10H10C12.2091 10 14 11.7909 14 14", stroke=color, stroke_width="1.33333", stroke_linecap="round", stroke_linejoin="round")],
            width=width, height=height, viewBox="0 0 16 16", fill="none", xmlns="http://www.w3.org/2000/svg", **props
        )

class NotionIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        return rx.html(
            'svg',
            [rx.html('path', d="M8 2C10.2091 2 12 3.79086 12 6C12 8.20914 10.2091 10 8 10C5.79086 10 4 8.20914 4 6C4 3.79086 5.79086 2 8 2Z", stroke=color, stroke_width="1.33333", stroke_linecap="round", stroke_linejoin="round")],
            [rx.html('path', d="M2 14C2 11.7909 3.79086 10 6 10H10C12.2091 10 14 11.7909 14 14", stroke=color, stroke_width="1.33333", stroke_linecap="round", stroke_linejoin="round")],
            width=width, height=height, viewBox="0 0 16 16", fill="none", xmlns="http://www.w3.org/2000/svg", **props
        )

class ResizeInputIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        return rx.html(
            'svg',
            [rx.html('path', d="M2 2H14V14H2V2Z", stroke=color, stroke_width="1.33333", stroke_linecap="round", stroke_linejoin="round")],
            [rx.html('path', d="M6 6H10", stroke=color, stroke_width="1.33333", stroke_linecap="round", stroke_linejoin="round")],
            [rx.html('path', d="M6 10H10", stroke=color, stroke_width="1.33333", stroke_linecap="round", stroke_linejoin="round")],
            width=width, height=height, viewBox="0 0 16 16", fill="none", xmlns="http://www.w3.org/2000/svg", **props
        )

class SalesforceIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        return rx.html(
            'svg',
            [rx.html('path', d="M8 2C10.2091 2 12 3.79086 12 6C12 8.20914 10.2091 10 8 10C5.79086 10 4 8.20914 4 6C4 3.79086 5.79086 2 8 2Z", stroke=color, stroke_width="1.33333", stroke_linecap="round", stroke_linejoin="round")],
            [rx.html('path', d="M2 14C2 11.7909 3.79086 10 6 10H10C12.2091 10 14 11.7909 14 14", stroke=color, stroke_width="1.33333", stroke_linecap="round", stroke_linejoin="round")],
            width=width, height=height, viewBox="0 0 16 16", fill="none", xmlns="http://www.w3.org/2000/svg", **props
        )

class SlackIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        return rx.html(
            'svg',
            [rx.html('path', d="M8 2C10.2091 2 12 3.79086 12 6C12 8.20914 10.2091 10 8 10C5.79086 10 4 8.20914 4 6C4 3.79086 5.79086 2 8 2Z", stroke=color, stroke_width="1.33333", stroke_linecap="round", stroke_linejoin="round")],
            [rx.html('path', d="M2 14C2 11.7909 3.79086 10 6 10H10C12.2091 10 14 11.7909 14 14", stroke=color, stroke_width="1.33333", stroke_linecap="round", stroke_linejoin="round")],
            width=width, height=height, viewBox="0 0 16 16", fill="none", xmlns="http://www.w3.org/2000/svg", **props
        )

class StripeIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        return rx.html(
            'svg',
            [rx.html('path', d="M8 2C10.2091 2 12 3.79086 12 6C12 8.20914 10.2091 10 8 10C5.79086 10 4 8.20914 4 6C4 3.79086 5.79086 2 8 2Z", stroke=color, stroke_width="1.33333", stroke_linecap="round", stroke_linejoin="round")],
            [rx.html('path', d="M2 14C2 11.7909 3.79086 10 6 10H10C12.2091 10 14 11.7909 14 14", stroke=color, stroke_width="1.33333", stroke_linecap="round", stroke_linejoin="round")],
            width=width, height=height, viewBox="0 0 16 16", fill="none", xmlns="http://www.w3.org/2000/svg", **props
        )

class ZapierIcon:
    @staticmethod
    @log_call
    def create(color: str = "black", width: Any = 16, height: Any = 16, **props):
        return rx.html(
            'svg',
            [rx.html('path', d="M8 2C10.2091 2 12 3.79086 12 6C12 8.20914 10.2091 10 8 10C5.79086 10 4 8.20914 4 6C4 3.79086 5.79086 2 8 2Z", stroke=color, stroke_width="1.33333", stroke_linecap="round", stroke_linejoin="round")],
            [rx.html('path', d="M2 14C2 11.7909 3.79086 10 6 10H10C12.2091 10 14 11.7909 14 14", stroke=color, stroke_width="1.33333", stroke_linecap="round", stroke_linejoin="round")],
            width=width, height=height, viewBox="0 0 16 16", fill="none", xmlns="http://www.w3.org/2000/svg", **props
        )
