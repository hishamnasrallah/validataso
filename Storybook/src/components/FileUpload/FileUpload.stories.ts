import type { Meta, StoryObj } from '@storybook/react';
import { FileUpload } from './FileUpload';

const meta: Meta<typeof FileUpload> = {
  title: 'Components/FileUpload',
  component: FileUpload,
  parameters: {
    layout: 'centered',
    docs: {
      description: {
        component: 'A file upload component with drag-and-drop functionality and visual file preview.',
      },
    },
  },
  argTypes: {
    acceptedTypes: {
      control: 'text',
      description: 'Accepted file types (comma-separated)',
    },
    maxSize: {
      control: 'number',
      description: 'Maximum file size in MB',
    },
    label: {
      control: 'text',
      description: 'Upload label text',
    },
    supportText: {
      control: 'text',
      description: 'Support text displayed below the label',
    },
    buttonText: {
      control: 'text',
      description: 'Button text',
    },
    disabled: {
      control: 'boolean',
      description: 'Whether the upload is disabled',
    },
    onFileSelect: {
      action: 'files-selected',
      description: 'Callback when files are selected',
    },
    onUpload: {
      action: 'files-uploaded',
      description: 'Callback when upload button is clicked',
    },
  },
  args: {
    onFileSelect: () => {},
    onUpload: () => {},
  },
  tags: ['autodocs'],
};

export default meta;
type Story = StoryObj<typeof meta>;

// Default story
export const Default: Story = {
  args: {},
};

// Custom label and text
export const CustomText: Story = {
  args: {
    label: 'Upload Your Profile Picture',
    supportText: 'Supported formats: PNG, JPG (max 5MB). Recommended size: 400 × 400 pixels',
    buttonText: 'Choose Files',
    maxSize: 5,
  },
};

// Disabled state
export const Disabled: Story = {
  args: {
    disabled: true,
    label: 'Upload Disabled',
    supportText: 'File upload is currently disabled',
  },
};

// Different file types
export const DocumentUpload: Story = {
  args: {
    acceptedTypes: '.pdf,.doc,.docx,.txt',
    label: 'Upload Documents',
    supportText: 'Supported formats: PDF, DOC, DOCX, TXT (max 10MB)',
    buttonText: 'Select Documents',
    maxSize: 10,
  },
};

// Image upload with specific requirements
export const ImageUpload: Story = {
  args: {
    acceptedTypes: '.jpg,.jpeg,.png,.gif,.webp',
    label: 'Upload Images',
    supportText: 'Supported formats: JPG, PNG, GIF, WebP (max 3MB). Minimum size: 300 × 300 pixels',
    buttonText: 'Add Images',
    maxSize: 3,
  },
};

// Minimal setup
export const Minimal: Story = {
  args: {
    label: 'Upload File',
    supportText: 'Any file type allowed',
    buttonText: 'Browse',
    acceptedTypes: '*',
  },
};

// With custom styling
export const CustomStyling: Story = {
  args: {
    className: 'max-w-md mx-auto',
    label: 'Drop files here',
    supportText: 'Drag and drop files or click to browse',
    buttonText: 'Select Files',
  },
};
