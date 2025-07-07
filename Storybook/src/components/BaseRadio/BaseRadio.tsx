import React from 'react';
import './baseRadio.scss';



interface BaseRadioProps {
    value: string;
    checked: boolean;
    disabled?: boolean;
    onChange: (value: string) => void;
}

export const BaseRadio: React.FC<BaseRadioProps> = ({
    value,
    checked,
    disabled,
    onChange
}) => {
    return (
        <div className="base-radio relative">
            <input type="radio" className="base-radio-input" checked={checked} onChange={() => onChange(value)} disabled={disabled} />
            <div className="base-radio-circle"></div>
        </div>
    )
}