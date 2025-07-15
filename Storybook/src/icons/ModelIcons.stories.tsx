import React from 'react';
import { MistralIcon } from './MistralIcon';
import { MetaIcon } from './MetaIcon';
import { GrokIcon } from './GrokIcon';
import { GeminiIcon } from './GeminiIcon';
import { DeepSeekIcon } from './DeepSeekIcon';
import { ClaudeIcon } from './ClaudeIcon';
import { ChatGptIcon } from './ChatGptIcon';

export default {
  title: 'Foundations/Model Icons',
  parameters: {
    docs: {
      description: {
        component: 'Collection of all available model icons in the project. Note: for some icons that use gradients, the color property will override the gradient with a solid color.',
      },
    },
  },
  argTypes: {
    color: {
      control: { type: 'color' },
      description: 'Color of the icon. If not set, default color will be used.',
    },
    size: {
      control: { type: 'range', min: 16, max: 64, step: 4 },
      description: 'Size of the icon',
      defaultValue: 32,
    },
  },
};

// Map of all available icons
const iconMap = {
  MistralIcon,
  MetaIcon,
  GrokIcon,
  GeminiIcon,
  DeepSeekIcon,
  ClaudeIcon,
  ChatGptIcon,
} as const;

export const ModelIcons = ({ color, size = 32 }: { color?: string; size?: number }) => (
  <div style={{ 
    display: 'grid', 
    gridTemplateColumns: 'repeat(auto-fill, minmax(120px, 1fr))', 
    gap: '24px',
    padding: '16px'
  }}>
    {Object.entries(iconMap).map(([name, IconComponent]) => (
      <div 
        key={name} 
        style={{ 
          display: 'flex',
          flexDirection: 'column',
          alignItems: 'center',
          padding: '16px',
          border: '1px solid #e1e5e9',
          borderRadius: '8px',
          backgroundColor: '#ffffff'
        }}
      >
        <div style={{ 
          marginBottom: '8px',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
          width: '48px',
          height: '48px'
        }}>
          <IconComponent 
            width={size} 
            height={size} 
            color={color}
          />
        </div>
        <div style={{ 
          fontSize: '12px',
          fontWeight: '500',
          textAlign: 'center',
          color: '#374151'
        }}>
          {name}
        </div>
      </div>
    ))}
  </div>
);

// Set default args for the ModelIcons story
ModelIcons.args = {
  size: 32,
};

ModelIcons.storyName = 'Model Icons'; 