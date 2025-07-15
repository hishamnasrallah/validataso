import { SidebarMaxIcon } from "@/icons/SidebarMaxIcon";
import ChatInput from "../ChatInput/ChatInput";
import './chat.scss';
import ChatMessage from "./ChatMessage";
import { useState } from "react";
import { ValidataIcon } from "@/icons/ValidataIcon";
import { Button } from "../Button/Button";


interface Message {
    id: string;
    content: string;
    role: 'user' | 'assistant';
}

interface ChatProps {
    type?: 'chat' | 'analysis';
    messages?: Message[];
}

const Chat = ({
    type = 'chat',
    messages = []
}: ChatProps) => {
    const [isOpen, setIsOpen] = useState(false);

    return (
        <div>
            <div className="chat-border bg-[#ebebef] p-1">
                <div className="chat rounded-[28px] flex flex-col">
                    <div className="chat-header p-4 flex items-center justify-between">
                        <p className="chat-header-title">
                            {type == "analysis" ? "Analysis Chat" : "Validata Chat"}
                        </p>
                        <div className="flex items-center gap-3">
                            {type == "analysis" && (
                                <Button size="sm">
                                    Suggested Inshights
                                </Button>
                            )}
                            <SidebarMaxIcon color="#9999AD"/>
                        </div>
                    </div>
                    <div className="chat-body flex-1 flex flex-col">

                    {messages.length == 0 && (
                        <ChatHello type={type} />
                    )}

                    </div>
                    {messages.length > 0 && (
                    <div className="chat-messages flex flex-col gap-3 mx-2">
                        {messages.map((message) => (
                            <ChatMessage key={message.id} message={message.content} role={message.role} />
                        ))}
                    </div>
                    )}
                    <ChatInput />
                </div>
            </div>
        </div>
    )
}

const ChatHello = ({
    type = 'chat',
}: {
    type: 'chat' | 'analysis';
}) => {
    return (
        <div className="chat-hello text-center my-auto mx-auto flex flex-col items-center justify-center flex-1">
            <div className="relative w-full h-16">
                <img src="/logoBackground.svg" alt="logoBackground" className="mx-auto chat-hello-logo-background"/>
                <div className="relative w-16 h-16 chat-hello-logo bg-white rounded-2xl flex items-center justify-center mx-auto z-10">
                    <ValidataIcon color="#9999AD" className="w-8 h-8"/>
                </div>
            </div>
            <h3 className="mt-5 chat-hello-title">{type == "analysis" ? "Analysis Chat" : "What would you like to validate today?"}</h3>
            <p className="mt-2 text-gray-500 chat-hello-description">{type == "analysis" ? "Type your request to modify this analysis. You can refine  insights, add new visualizations, filter data, focus on specific  segments, or request recommendations - all from this chat." : "Tell us your survey’s purpose, audience, and question types."}</p>
            {type == "analysis" && (
                <div className="flex flex-col">
                    <div className="my-6" style={{borderTop: "1px solid #edeef2"}}></div>
                    <p className="chat-hello-example-heading mb-2">For example:</p>
                    <div className="chat-hello-example">
                        <button type="button" className="chat-hello-example-button py-1 px-2 text-sm mt-2">Add a breakdown of responses by age group</button>
                        <button type="button" className="chat-hello-example-button py-1 px-2 mt-2 text-sm">Filter results to show only remote workers</button>
                        <button type="button" className="chat-hello-example-button py-1 px-2 mt-2 text-sm">Show correlation between job satisfaction and tenure</button>
                    </div>
                </div>
            )}
        </div>
    )
}

export default Chat;