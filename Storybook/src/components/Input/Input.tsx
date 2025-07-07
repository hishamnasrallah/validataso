import React, { useState } from 'react';
import { PlusIcon } from '@/icons/PlusIcon';
import { EyeIcon } from '@/icons/EyeIcon';
import { EyeHiddenIcon } from '@/icons/EyeHiddenIcon';
import { InfoNeutralIcon } from '@/icons/InfoNeutralIcon';
import { Tooltip } from '@/components/Tooltip/Tooltip';
import { BaseRadio } from '../BaseRadio/BaseRadio';

export interface InputProps {
  label?: string;
  required?: boolean;
  optionalText?: string;
  tooltipText?: string;
  placeholder?: string;
  value?: string;
  type?: 'text' | 'email' | 'switch' | 'tel' | 'password' | 'number' | 'radio' | 'checkbox';
  showLeftIcon?: boolean;
  showRightIcon?: boolean;
  isPassword?: boolean;
  hintText?: string;
  disabled?: boolean;
  error?: boolean;
  size?: 'sm' | 'md' | 'lg';
  className?: string;
  onChange?: (value: string) => void;
  onFocus?: () => void;
  onBlur?: () => void;
}

export const Input: React.FC<InputProps> = ({
  label,
  required = false,
  optionalText = '(Optional)',
  tooltipText = 'Prototype',
  placeholder = 'Enter text...',
  value = '',
  type = 'text',
  showLeftIcon = false,
  showRightIcon = false,
  isPassword = false,
  hintText,
  disabled = false,
  error = false,
  size = 'md',
  className = '',
  onChange,
  onFocus,
  onBlur,
}) => {
  const [showPassword, setShowPassword] = useState(false);
  const [inputValue, setInputValue] = useState(value);

  const handleInputChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const newValue = e.target.value;
    setInputValue(newValue);
    onChange?.(newValue);
  };

  const togglePasswordVisibility = () => {
    setShowPassword(!showPassword);
  };

  const inputType = isPassword ? (showPassword ? 'text' : 'password') : type;

  const sizeClasses = {
    sm: 'h-8 text-sm',
    md: 'h-9 text-sm',
    lg: 'h-10 text-base',
  };

  const containerClass = `w-full ${className} flex gap-2 items-start`;
  
  const inputClass = `
    w-full ${sizeClasses[size]} px-3 py-2 
    bg-white border border-[#DFE1E6] rounded-xl
    text-[#060510] placeholder-[#999AAD]
    focus:outline-none focus:ring-2 focus:ring-[#155DFC] focus:border-[#155DFC]
    disabled:bg-gray-50 disabled:text-gray-400 disabled:cursor-not-allowed
    ${error ? 'border-red-500 focus:ring-red-500 focus:border-red-500' : ''}
    ${showLeftIcon ? 'pl-10' : ''}
    ${showRightIcon || isPassword ? 'pr-10' : ''}
    shadow-sm
  `.replace(/\s+/g, ' ').trim();

  return (
    <div className={containerClass}>
      {type === 'radio' && (
          <div>
            <BaseRadio value="radio" checked={false} onChange={() => {}} />
          </div>
        )}
        <div>
      {/* Label */}
      {label && (
        <div className="flex items-center gap-0.5 mb-1">
          <label className="text-sm font-medium text-[#060510]">
            {label}
          </label>
          {required && (
            <span className="text-[#155DFC] text-sm font-medium">*</span>
          )}
          {!required && optionalText && (
            <span className="text-[#6A6A7E] text-sm ml-2">{optionalText}</span>
          )}
          {tooltipText && (
            <Tooltip text={tooltipText} direction="top">
              <div className="ml-2 cursor-help">
                <InfoNeutralIcon className="w-4 h-4 text-[#B8BAC5]" />
              </div>
            </Tooltip>
          )}
        </div>
      )}



        {type === 'checkbox' && (
          <div className="absolute left-3 top-1/2 transform -translate-y-1/2">
            {/* <CheckboxIcon className="w-4 h-4 text-[#999AAD]" /> */}
          </div>
        )}

{['text', 'email', 'password', 'number', 'tel'].includes(type) && (
      <div className="relative">
        {/* Left Icon */}
        {showLeftIcon && (
          <div className="absolute left-3 top-1/2 transform -translate-y-1/2">
            <PlusIcon className="w-4 h-4 text-[#999AAD]" />
          </div>
        )}

        

        
          <input
            type={inputType}
            value={inputValue}
            placeholder={placeholder}
            disabled={disabled}
            className={inputClass}
            onChange={handleInputChange}
            onFocus={onFocus}
            onBlur={onBlur}
          />
        

        {/* Right Icons */}
        <div className="absolute right-3 top-1/2 transform -translate-y-1/2 flex items-center gap-2">
          {isPassword && (
            <button
              type="button"
              onClick={togglePasswordVisibility}
              className="p-1 hover:bg-gray-100 rounded transition-colors"
              tabIndex={-1}
            >
              {showPassword ? (
                <EyeHiddenIcon className="w-4 h-4 text-[#999AAD]" />
              ) : (
                <EyeIcon className="w-4 h-4 text-[#999AAD]" />
              )}
            </button>
          )}
          {showRightIcon && !isPassword && (
            <PlusIcon className="w-4 h-4 text-[#999AAD]" />
          )}
        </div>
      </div>
      )}

      {/* Hint Text */}
      {hintText && (
        <div className="flex items-center gap-1 mt-1">
          {['text', 'email', 'password', 'number', 'tel'].includes(type) && (
            <InfoNeutralIcon className="w-4 h-4 text-[#B8BAC5]" />
          )}
          <span className="text-sm text-[#6A6A7E]">{hintText}</span>
        </div>
      )}
      </div>
    </div>
  );
};
