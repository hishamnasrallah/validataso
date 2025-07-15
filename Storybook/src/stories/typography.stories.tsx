import type { Meta, StoryObj } from '@storybook/react';
import React from 'react';

const meta: Meta = {
    title: 'Foundations/Typography',
    parameters: {
      layout: 'padded',
    },
  };
  
  export default meta;

  type Story = StoryObj;

const typographyScales = [
  {
    name: 'text-9xl',
    class: 'text-9xl leading-none font-normal',
    description: 'Inter - Regular',
    specs: '128px / 128.00px / -2.00% / Original'
  },
  {
    name: 'text-9xl',
    class: 'text-9xl leading-none font-medium',
    description: 'Inter - Medium',
    specs: '128px / 128.00px / -2.00% / Original'
  },
  {
    name: 'text-9xl',
    class: 'text-9xl leading-none font-semibold',
    description: 'Inter - Semi Bold',
    specs: '128px / 128.00px / -2.00% / Original'
  },
  {
    name: 'text-9xl',
    class: 'text-9xl leading-none font-bold',
    description: 'Inter - Bold',
    specs: '128px / 128.00px / -2.00% / Original'
  },
  {
    name: 'text-8xl',
    class: 'text-8xl leading-none font-normal tracking-tight',
    description: 'Inter - Regular',
    specs: '96px / 96.00px / -1.50% / Original'
  },
  {
    name: 'text-8xl',
    class: 'text-8xl leading-none font-medium tracking-tight',
    description: 'Inter - Medium',
    specs: '96px / 96.00px / -1.50% / Original'
  },
  {
    name: 'text-7xl',
    class: 'text-7xl leading-none font-semibold tracking-tight',
    description: 'Inter - Semi Bold',
    specs: '72px / 72.00px / -1.25% / Original'
  },
  {
    name: 'text-7xl',
    class: 'text-7xl leading-none font-bold tracking-tight',
    description: 'Inter - Bold',
    specs: '72px / 72.00px / -1.25% / Original'
  },
  {
    name: 'text-6xl',
    class: 'text-6xl leading-none font-normal',
    description: 'Inter - Regular',
    specs: '60px / 60.00px / -1.00% / Original'
  },
  {
    name: 'text-6xl',
    class: 'text-6xl leading-none font-medium',
    description: 'Inter - Medium',
    specs: '60px / 60.00px / -1.00% / Original'
  },
  {
    name: 'text-6xl',
    class: 'text-6xl leading-none font-semibold',
    description: 'Inter - Semi Bold',
    specs: '60px / 60.00px / -1.00% / Original'
  },
  {
    name: 'text-6xl',
    class: 'text-6xl leading-none font-bold',
    description: 'Inter - Bold',
    specs: '60px / 60.00px / -1.00% / Original'
  },
  {
    name: 'text-5xl',
    class: 'text-5xl leading-none font-normal',
    description: 'Inter - Regular',
    specs: '48px / 48.00px / -0.75% / Original'
  },
  {
    name: 'text-5xl',
    class: 'text-5xl leading-none font-medium',
    description: 'Inter - Medium',
    specs: '48px / 48.00px / -0.75% / Original'
  },
  {
    name: 'text-5xl',
    class: 'text-5xl leading-none font-semibold',
    description: 'Inter - Semi Bold',
    specs: '48px / 48.00px / -0.75% / Original'
  },
  {
    name: 'text-5xl',
    class: 'text-5xl leading-none font-bold',
    description: 'Inter - Bold',
    specs: '48px / 48.00px / -0.75% / Original'
  },
  {
    name: 'text-4xl',
    class: 'text-4xl leading-none font-normal',
    description: 'Inter - Regular',
    specs: '36px / 36.00px / -0.50% / Original'
  },
  {
    name: 'text-4xl',
    class: 'text-4xl leading-none font-medium',
    description: 'Inter - Medium',
    specs: '36px / 36.00px / -0.50% / Original'
  },
  {
    name: 'text-4xl',
    class: 'text-4xl leading-none font-semibold',
    description: 'Inter - Semi Bold',
    specs: '36px / 36.00px / -0.50% / Original'
  },
  {
    name: 'text-4xl',
    class: 'text-4xl leading-none font-bold',
    description: 'Inter - Bold',
    specs: '36px / 36.00px / -0.50% / Original'
  },
  {
    name: 'text-3xl',
    class: 'text-3xl leading-none font-normal',
    description: 'Inter - Regular',
    specs: '30px / 30.00px / -0.25% / Original'
  },
  {
    name: 'text-3xl',
    class: 'text-3xl leading-none font-medium',
    description: 'Inter - Medium',
    specs: '30px / 30.00px / -0.25% / Original'
  },
  {
    name: 'text-3xl',
    class: 'text-3xl leading-none font-semibold',
    description: 'Inter - Semi Bold',
    specs: '30px / 30.00px / -0.25% / Original'
  },
  {
    name: 'text-3xl',
    class: 'text-3xl leading-none font-bold',
    description: 'Inter - Bold',
    specs: '30px / 30.00px / -0.25% / Original'
  },
  {
    name: 'text-2xl',
    class: 'text-2xl leading-none font-normal',
    description: 'Inter - Regular',
    specs: '24px / 24.00px / 0.00% / Original'
  },
  {
    name: 'text-2xl',
    class: 'text-2xl leading-none font-medium',
    description: 'Inter - Medium',
    specs: '24px / 24.00px / 0.00% / Original'
  },
  {
    name: 'text-2xl',
    class: 'text-2xl leading-none font-semibold',
    description: 'Inter - Semi Bold',
    specs: '24px / 24.00px / 0.00% / Original'
  },
  {
    name: 'text-2xl',
    class: 'text-2xl leading-none font-bold',
    description: 'Inter - Bold',
    specs: '24px / 24.00px / 0.00% / Original'
  },
  {
    name: 'text-xl',
    class: 'text-xl leading-none font-normal',
    description: 'Inter - Regular',
    specs: '20px / 20.00px / 0.00% / Original'
  },
  {
    name: 'text-xl',
    class: 'text-xl leading-none font-medium',
    description: 'Inter - Medium',
    specs: '20px / 20.00px / 0.00% / Original'
  },
  {
    name: 'text-xl',
    class: 'text-xl leading-none font-semibold',
    description: 'Inter - Semi Bold',
    specs: '20px / 20.00px / 0.00% / Original'
  },
  {
    name: 'text-xl',
    class: 'text-xl leading-none font-bold',
    description: 'Inter - Bold',
    specs: '20px / 20.00px / 0.00% / Original'
  },
  {
    name: 'text-lg',
    class: 'text-lg leading-none font-normal',
    description: 'Inter - Regular',
    specs: '18px / 18.00px / 0.00% / Original'
  },
  {
    name: 'text-lg',
    class: 'text-lg leading-none font-medium',
    description: 'Inter - Medium',
    specs: '18px / 18.00px / 0.00% / Original'
  },
  {
    name: 'text-lg',
    class: 'text-lg leading-none font-semibold',
    description: 'Inter - Semi Bold',
    specs: '18px / 18.00px / 0.00% / Original'
  },
  {
    name: 'text-lg',
    class: 'text-lg leading-none font-bold',
    description: 'Inter - Bold',
    specs: '18px / 18.00px / 0.00% / Original'
  },
  {
    name: 'text-base',
    class: 'text-base leading-none font-normal',
    description: 'Inter - Regular',
    specs: '16px / 16.00px / 0.00% / Original'
  },
  {
    name: 'text-base',
    class: 'text-base leading-none font-medium',
    description: 'Inter - Medium',
    specs: '16px / 16.00px / 0.00% / Original'
  },
  {
    name: 'text-base',
    class: 'text-base leading-none font-semibold',
    description: 'Inter - Semi Bold',
    specs: '16px / 16.00px / 0.00% / Original'
  },
  {
    name: 'text-base',
    class: 'text-base leading-none font-bold',
    description: 'Inter - Bold',
    specs: '16px / 16.00px / 0.00% / Original'
  },
  {
    name: 'text-sm',
    class: 'text-sm leading-none font-normal',
    description: 'Inter - Regular',
    specs: '14px / 14.00px / 0.00% / Original'
  },
  {
    name: 'text-sm',
    class: 'text-sm leading-none font-medium',
    description: 'Inter - Medium',
    specs: '14px / 14.00px / 0.00% / Original'
  },
  {
    name: 'text-sm',
    class: 'text-sm leading-none font-semibold',
    description: 'Inter - Semi Bold',
    specs: '14px / 14.00px / 0.00% / Original'
  },
  {
    name: 'text-sm',
    class: 'text-sm leading-none font-bold',
    description: 'Inter - Bold',
    specs: '14px / 14.00px / 0.00% / Original'
  },
  {
    name: 'text-xs',
    class: 'text-xs leading-none font-normal',
    description: 'Inter - Regular',
    specs: '12px / 12.00px / 0.00% / Original'
  },
  {
    name: 'text-xs',
    class: 'text-xs leading-none font-medium',
    description: 'Inter - Medium',
    specs: '12px / 12.00px / 0.00% / Original'
  },
  {
    name: 'text-xs',
    class: 'text-xs leading-none font-semibold',
    description: 'Inter - Semi Bold',
    specs: '12px / 12.00px / 0.00% / Original'
  },
  {
    name: 'text-xs',
    class: 'text-xs leading-none font-bold',
    description: 'Inter - Bold',
    specs: '12px / 12.00px / 0.00% / Original'
  }
];

const TypographyRow: React.FC<{ 
  name: string; 
  className: string; 
  description: string; 
  specs: string; 
}> = ({ name, className, description, specs }) => {
  return (
    <div className="flex items-center gap-12 py-8 border-b border-gray-100">
      <div className="w-40 flex-shrink-0">
        <div className="text-sm font-medium text-blue-600 mb-1">{className}</div>
        <div className="text-sm text-gray-900 mb-1">{description}</div>
        <div className="text-xs text-gray-500">{specs}</div>
     
      </div>
      
      
      <div className="flex-1">
        <div className={className + ' text-[#060510]'}>
          Validate Everything
        </div>
      </div>
    </div>
  );
};

export const Typography: Story = {
  render: () => {
    return (
      <div className="p-8 bg-white font-sans">
        <div className="mb-8 pb-8 border-b-2 border-black">
          <h1 className="text-3xl font-bold text-black mb-2">Typography</h1>
        </div>
        
        <div className="space-y-0">
          {typographyScales.map((typography, index) => (
            <TypographyRow
              key={index}
              name={typography.name}
              className={typography.class}
              description={typography.description}
              specs={typography.specs}
            />
          ))}
        </div>
        
        <div className="mt-8 pt-8 border-t-2 border-black">
          <p className="text-sm text-gray-600">
            Typography scale using Tailwind CSS classes with Inter font family
          </p>
        </div>
      </div>
    );
  },
};