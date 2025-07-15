import { Button } from '../Button/Button';
import './chatMessage.scss';
import { ValidataIcon } from '../../icons/ValidataIcon';
import { AcceptIcon } from '../../icons/AcceptIcon';
import { DeclineIcon } from '../../icons/DeclineIcon';
import ButtonIcon from '../ButtonIcon/ButtonIcon';

interface ChatMessageProps {
    message: string;
    role: 'user' | 'assistant';
}

const ChatMessage = ({
    message,
    role
} : ChatMessageProps) => {


    if (role == 'user') {
        return (
            <div className="py-2 px-3 chat-message-user" dangerouslySetInnerHTML={{ __html: message }} />
        )
    }

    return (
        <div className="chat-message-assistant-container">
            <div className="py-2 px-3 chat-message-assistant" dangerouslySetInnerHTML={{ __html: message }} />
            <div className="chat-message-assistant-actions flex items-center justify-between p-2">
                <div className='flex gap-2'>
                    <Button leftIcon={<AcceptIcon />} variant="secondary-outline" size="sm">
                        Approve
                    </Button>
                    <Button leftIcon={<DeclineIcon
 />} variant="secondary-outline" size="sm">
                        Decline
                    </Button>
                </div>
                <div className='flex gap-1 items-center'>
                    <ButtonIcon icon={<ValidataIcon />} size="sm" onClick={() => {}} />

                </div>
            </div>
        </div>
    )
}

export default ChatMessage;