import { Button } from '../Button/Button';
import './chatInput.scss';
import { EnterIcon } from '../../icons/EnterIcon';
import { useState } from 'react';
import { PlusIcon } from '../../icons/PlusIcon';
import ButtonIcon from '../ButtonIcon/ButtonIcon';
import { Thinking1Icon } from '../../icons/Thinking1Icon';
import { AttachmentIcon } from '../../icons/AttachmentIcon';
import SelectModelAI from '../SelectModelAi/SelectModelAi';
import { Tooltip } from '../Tooltip/Tooltip';

const ChatInput = () => {

    const [message, setMessage] = useState('');
    const [attachments, setAttachments] = useState<File[]>([]);

    return (
        <div className="chat-input p-3 m-2 rounded-3">
            <textarea className="chat-input-textarea" placeholder="Type your message here..." value={message} onChange={(e) => setMessage(e.target.value)} />
            <div className="chat-input-actions flex items-center justify-between pt-3 gap-2">
                <div className='flex gap-2'>
                    <Tooltip text="Attach files">
                        <ButtonIcon icon={<AttachmentIcon />} size="sm" onClick={() => {}} />
                    </Tooltip>
                    <SelectModelAI/>
                    <Tooltip text="Think before responding">
                        <Button variant="secondary-outline" size="sm" leftIcon={<Thinking1Icon/>}>Thinking</Button>
                    </Tooltip>
                </div>
                <Button variant="primary" size="sm" disabled={!message} rightIcon={<EnterIcon />}>Send</Button>
            </div>
        </div>
    )
}

export default ChatInput;