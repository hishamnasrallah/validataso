import React from "react";
import "./checkbox.scss"
import { CheckIcon } from "@/icons/CheckIcon";
import { MinusIcon } from "@/icons/MinusIcon";

interface CheckboxProps {
    checked?: boolean;
    variant?: 'default' | 'indeterminate';
    value?: string;
    onChange?: (event: React.ChangeEvent<HTMLInputElement>) => void;
    disabled?: boolean;
}

const Checkbox: React.FC<CheckboxProps> = (
    {
        checked,
        variant,
        value,
        onChange,
        disabled
    }
) => {
    return (
        <div className={`checkbox ${variant === 'indeterminate' ? 'indeterminate' : ''} ${disabled ? 'disabled' : ''}`}>
            <div className={`checkbox-container w-4 h-4 ${checked ? 'checkbox-container-checked' : ''}`}>
                {variant === 'indeterminate' ? <MinusIcon className="checkbox-icon" color="#fff" width={16} height={16}/> : <CheckIcon className="checkbox-icon" color="#fff" width={16} height={16}/>}
            </div>
            <input type="checkbox" id="checkbox" checked={checked} value={value} onChange={onChange} disabled={disabled}/>
        </div>
    )
}

export default Checkbox;