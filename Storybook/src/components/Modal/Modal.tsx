import "./modal.scss"
import { CloseIcon } from "@/icons/CloseIcon"

interface ModalProps {
    children: React.ReactNode;
    open: boolean;
    onClose: () => void;
    title: string;
    rightItem: React.ReactNode;
}


const Modal = (
    {
        children,
        open,
        onClose,
        title,
        rightItem,
    }
) => {
    return (
        <div className="modal">
            <div className="bg-[#fff] modal-header p-[20px] flex justify-between items-center">
                <p className="modal-header-title">{title}</p>
                <div className="flex items-center gap-2">
                    {rightItem}
                
                <button className="modal-header-close" onClick={onClose}>
                    <CloseIcon/>
                </button>
                </div>
            </div>
            <div className="modal-content">
                {children}
            </div>
        </div>
    )
}

export default Modal;