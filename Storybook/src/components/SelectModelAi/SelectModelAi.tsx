import { useState } from "react";
import { Model } from "../../types/Model";
import { ClaudeIcon } from "../../icons/ClaudeIcon";
import './selectModelAi.scss';
import { ChevronBottomIcon } from "../../icons/ChevronBottomIcon";

const dumpModels: Model[] = [
    {
        id: '1',
        name: 'Claude 3.7',
        description: 'Best for complex tasks',
        tag: 'Sonnet',
        icon: <ClaudeIcon/>
    },
    {
        id: '2',
        name: 'Claude 3.5',
        description: 'Balanced performance',
        tag: 'Sonnet',
        icon: <ClaudeIcon/>
    },
    {
        id: '3',
        name: 'Claude 3',
        description: 'Deep analysis expert',
        tag: 'Opus',
        icon: <ClaudeIcon/>
    }
]

const SelectModelAI = () => {

    const [models, _] = useState<Model[]>(dumpModels);
    const [selectedModel, setSelectedModel] = useState<number>(0);
    const [isOpen, setIsOpen] = useState(false);

    return (
        <div className="relative select-model-ai">
            <div className="flex items-center gap-2 select-model-ai-selected py-1.5 px-2" onClick={() => setIsOpen(!isOpen)}>
                <ClaudeIcon className="w-4 h-4"/>
                <div className="flex-1">
                    <p className="text-sm"><b className="select-model-ai-name">{models[selectedModel].name}</b> <span className="select-model-ai-tag">({models[selectedModel].tag})</span></p>
                </div>
                <div className={`select-model-ai-chevron transition-transform duration-300 ${isOpen ? 'rotate-180' : ''}`}>
                    <ChevronBottomIcon className="w-4 h-4" color="#9999AD"/>
                </div>
            </div>
            <div className={`${isOpen ? 'block' : 'hidden'} select-model-ai-options absolute p-1`}>
                {models.map((model, index) => (
                    <ModelItem model={model} key={index} setSelectedModel={setSelectedModel} index={index}/>
                ))}
            </div>
        </div>
    )
}

const ModelItem = ({model, setSelectedModel, index}: {model: Model, setSelectedModel: (index: number) => void, index: number}) => {
    return (
        <div className="flex items-center gap-2 py-1.5 px-2" onClick={() => setSelectedModel(index)}>
            <ClaudeIcon className="w-4 h-4"/>
            <div className="flex-1">
                <p className="text-sm"><b className="select-model-ai-name">{model.name}</b> <span className="select-model-ai-tag">({model.tag})</span></p>
                <p className="text-xs text-gray-600">{model.description}</p>
            </div>
        </div>
    )
}

export default SelectModelAI;