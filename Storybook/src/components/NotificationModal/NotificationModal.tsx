import { Button } from "../Button/Button"
import ButtonIcon from "../ButtonIcon/ButtonIcon"
import { CloseIcon } from "@/icons/CloseIcon"
import Modal from "../Modal/Modal"

interface NotificationModalProps {
    isOpen?: boolean;
    onClose?: () => void;
}

const NotificationModal = ({
    isOpen = false,
    onClose = () => {}
}: NotificationModalProps) => {
    
    return (
        <Modal
            title={"Notifications"}
            open={isOpen}
            onClose={onClose}
            rightItem={
                <>
                    <Button size="xs">Mark all as read</Button>
                </>
            }
        >
            <div className="p-4">
                <p>No notifications yet.</p>
            </div>
        </Modal>
    )
}

export default NotificationModal;