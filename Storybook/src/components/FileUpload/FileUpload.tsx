import React, { useState, useRef } from 'react';
import { Button } from '../Button/Button';
import { PublishIcon } from '../../icons/PublishIcon';
import './fileupload.scss';

interface FileUploadProps {
  onFileSelect?: (files: FileList) => void;
  onUpload?: (files: FileList) => void;
  acceptedTypes?: string;
  maxSize?: number; // in MB
  className?: string;
  label?: string;
  supportText?: string;
  buttonText?: string;
  disabled?: boolean;
}

export const FileUpload: React.FC<FileUploadProps> = ({
  onFileSelect,
  onUpload,
  acceptedTypes = '.png,.jpg,.jpeg,.svg',
  maxSize = 2,
  className = '',
  label = 'Upload your logo',
  supportText = 'Supported formats: PNG, JPG, SVG (max 2MB) The uploaded logo must be at least 200 × 80 pixels',
  buttonText = 'Upload Files',
  disabled = false
}) => {
  const [dragActive, setDragActive] = useState(false);
  const [selectedFiles, setSelectedFiles] = useState<FileList | null>(null);
  const inputRef = useRef<HTMLInputElement>(null);

  const handleDrag = (e: React.DragEvent) => {
    e.preventDefault();
    e.stopPropagation();
    if (e.type === 'dragenter' || e.type === 'dragover') {
      setDragActive(true);
    } else if (e.type === 'dragleave') {
      setDragActive(false);
    }
  };

  const handleDrop = (e: React.DragEvent) => {
    e.preventDefault();
    e.stopPropagation();
    setDragActive(false);
    
    if (disabled) return;
    
    if (e.dataTransfer.files && e.dataTransfer.files[0]) {
      const files = e.dataTransfer.files;
      setSelectedFiles(files);
      onFileSelect?.(files);
    }
  };

  const handleChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    e.preventDefault();
    if (disabled) return;
    
    if (e.target.files && e.target.files[0]) {
      const files = e.target.files;
      setSelectedFiles(files);
      onFileSelect?.(files);
    }
  };

  const onButtonClick = () => {
    inputRef.current?.click();
  };

  const handleUpload = () => {
    if (selectedFiles) {
      onUpload?.(selectedFiles);
    }
  };

  return (
    <div className={`file-upload ${className}`}>
      <div
        className={`
          relative flex flex-col items-center justify-center
          w-full p-8
          border border-dashed rounded-2xl
          transition-colors duration-200
          ${dragActive ? 'border-blue-400 bg-blue-50' : 'border-[#D7D9DF]'}
          ${disabled ? 'opacity-50 cursor-not-allowed' : 'cursor-pointer hover:border-gray-400'}
        `}
        onDragEnter={handleDrag}
        onDragLeave={handleDrag}
        onDragOver={handleDrag}
        onDrop={handleDrop}
        onClick={onButtonClick}
      >
        <div className="relative mb-1 file-upload-icon aspect-square">
          
          <img src="/files.svg" className="w-full h-full object-contain file-upload-icon-docs" />

          <div className="absolute file-upload-icon-plus">
            <svg width="20" height="20" viewBox="0 0 20 20" fill="none" className="w-5 h-5">
              <path d="M10 4.16667V15.8333M4.16667 10H15.8333" stroke="white" strokeWidth="1.5" strokeLinecap="round"/>
            </svg>
          </div>
        </div>

        {/* Main Text */}
        <div className="text-center">
          <h2 className="text-base text-[#060510] mb-2">
            <span className="font-medium">Choose file</span>
            <span className="text-gray-500 font-normal"> or drag it here</span>
          </h2>
          <div className="text-center max-w-[400px] mx-auto mb-4">
            <p className="text-xs text-gray-600 leading-5">
            Supported formats: PNG, JPG, SVG (max 2MB)<br/>
            The uploaded logo must be at least 200 × 80 pixels
            </p>
        </div>
        <div className="flex justify-center">
        <Button
          variant="secondary-outline"
          size="sm"
          onClick={selectedFiles ? handleUpload : onButtonClick}
          disabled={disabled}
        >
          {selectedFiles ? buttonText : 'Choose file'}
        </Button>
      </div>
        </div>

        <input
          ref={inputRef}
          type="file"
          multiple
          accept={acceptedTypes}
          onChange={handleChange}
          className="hidden"
          disabled={disabled}
        />
      </div>

      {selectedFiles && (
        <div className="mt-4 text-sm text-gray-600 text-center">
          <p>{selectedFiles.length} file(s) selected:</p>
          <ul className="mt-2 space-y-1">
            {Array.from(selectedFiles).slice(0, 3).map((file, index) => (
              <li key={index} className="text-xs">
                {file.name} ({(file.size / 1024 / 1024).toFixed(2)} MB)
              </li>
            ))}
            {selectedFiles.length > 3 && (
              <li className="text-xs text-gray-500">
                ... and {selectedFiles.length - 3} more
              </li>
            )}
          </ul>
        </div>
      )}
    </div>
  );
};
