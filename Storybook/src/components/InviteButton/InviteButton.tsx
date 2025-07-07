import { Avatar } from "../Avatar/Avatar";
import { Button } from "../Button/Button";
import CopyButton from "../CopyButton/CopyButton";
import Modal from "../Modal/Modal";
import "./inviteButton.scss"
import { useState } from "react";

interface InviteButtonProps {
    text: string;
    onClick: () => void;
}


const InviteButton = (
    {
        text,
        onClick,
    }
: InviteButtonProps) => {
    const [open, setOpen] = useState(false);


    const handleClick = () => {
        setOpen(!open);
        onClick();
    }

    return (
        <div>
        <button className="invite-button flex items-center" onClick={handleClick}>
            <div className="invite-button-avatar p-1">
                <Avatar size="24" letter="M" color="green" type="rounded" />
                <Avatar size="24" letter="K" color="purple" type="rounded" />
            </div>
            <div className="px-2 invite-button-text">
                {text}
            </div>
        </button>
        <Modal open={open} onClose={() => {setOpen(false)}} title="Invite to collaborate" rightItem={
            <CopyButton text="Share link" size="xs" onClick={() => {}} />
        }>
            <div>
                <h1>Invite</h1>
            </div>
            <div>
                <h1>Invite</h1>
            </div>
        </Modal>
        </div>
    )
}

export default InviteButton;