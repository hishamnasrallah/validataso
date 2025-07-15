import type { Meta, StoryObj } from '@storybook/react';
import React from 'react';

const meta: Meta = {
  title: 'Foundations/Colors',
  parameters: {
    layout: 'padded',
  },
};

export default meta;

type Story = StoryObj;

const colorScales = {
  backgrounds: {
    'title': "Uncategorized",
    'colors': [
      {
        'name': 'White',
        'hex': '#FFFFFF'
      }
    ]
  },
  gray: {
    'title': "Gray",
    'colors': [
      {
        'name': '50',
        'hex': '#F7F7F8',
        'description': "Background"
      },
      {
        'name': '100',
        'hex': '#EDEEF2',
        'description': "Hover"
      },
      {
        'name': '200',
        'hex': '#DFE1E6',
        'description': "Border, Divider"
      },
      {
        'name': '300',
        'hex': '#D7D9DE',
        'description': "Subtle borders"
      },
      {
        'name': '400',
        'hex': '#B9BABD',
        'description': "Disabled text"
      },
      {
        'name': '500',
        'hex': '#9999AD',
        'description': "Secondary text"
      },
      {
        'name': '600',
        'hex': '#6A6A7E',
        'description': "Body text"
      },
      {
        'name': '700',
        'hex': '#4C4C5C',
        'description': "Headings"
      },
      {
        'name': '800',
        'hex': '#2F2E3A',
        'description': "Dark text"
      },
      {
        'name': '900',
        'hex': '#1B1925',
        'description': "Darkest"
      },
      {
        'name': '950',
        'hex': '#060510',
        'description': "Primary text"
      }
    ]
  },
  white: {
    'title': "White (Transparent White Shades)",
    'colors': [
      {
        'name': '50',
        'hex': 'rgba(255, 255, 255, 0.05)',
        'description': "Subtle overlay"
      },
      {
        'name': '100',
        'hex': 'rgba(255, 255, 255, 0.10)',
        'description': "Light overlay"
      },
      {
        'name': '200',
        'hex': 'rgba(255, 255, 255, 0.20)',
        'description': "Soft overlay"
      },
      {
        'name': '300',
        'hex': 'rgba(255, 255, 255, 0.30)',
        'description': "Medium overlay"
      },
      {
        'name': '400',
        'hex': 'rgba(255, 255, 255, 0.40)',
        'description': "Strong overlay"
      },
      {
        'name': '500',
        'hex': 'rgba(255, 255, 255, 0.50)',
        'description': "Semi-transparent"
      },
      {
        'name': '600',
        'hex': 'rgba(255, 255, 255, 0.60)',
        'description': "More opaque"
      },
      {
        'name': '700',
        'hex': 'rgba(255, 255, 255, 0.70)',
        'description': "Mostly opaque"
      },
      {
        'name': '800',
        'hex': 'rgba(255, 255, 255, 0.80)',
        'description': "Very opaque"
      },
      {
        'name': '900',
        'hex': 'rgba(255, 255, 255, 0.90)',
        'description': "Nearly solid"
      }
    ]
  },
  dark: {
     'title': "Dark (Transparent Gray 950 shades)",
     'colors': [
       {
         'name': '50',
         'hex': 'rgba(6, 5, 16, 0.03)',
         'description': "Subtle overlay"
       },
       {
         'name': '100',
         'hex': 'rgba(6, 5, 16, 0.05)',
         'description': "Light overlay"
       },
       {
         'name': '200',
         'hex': 'rgba(6, 5, 16, 0.10)',
         'description': "Soft overlay"
       },
       {
         'name': '300',
         'hex': 'rgba(6, 5, 16, 0.20)',
         'description': "Medium overlay"
       },
       {
         'name': '400',
         'hex': 'rgba(6, 5, 16, 0.30)',
         'description': "Strong overlay"
       },
       {
         'name': '500',
         'hex': 'rgba(6, 5, 16, 0.40)',
         'description': "Semi-transparent"
       },
       {
         'name': '600',
         'hex': 'rgba(6, 5, 16, 0.50)',
         'description': "More opaque"
       },
       {
         'name': '700',
         'hex': 'rgba(6, 5, 16, 0.60)',
         'description': "Mostly opaque"
       },
       {
         'name': '800',
         'hex': 'rgba(6, 5, 16, 0.70)',
         'description': "Very opaque"
       },
       {
         'name': '900',
         'hex': 'rgba(6, 5, 16, 0.80)',
         'description': "Nearly solid"
       },
       {
         'name': '950',
         'hex': 'rgba(6, 5, 16, 0.90)',
         'description': "Almost solid"
       }
     ]
  },
     blue: {
     'title': "Blue",
     'colors': [
       {
         'name': '50',
         'hex': '#EFF6FF',
         'description': "Background"
       },
       {
         'name': '100',
         'hex': '#DAE7FF',
         'description': "Hover"
       },
       {
         'name': '200',
         'hex': '#BEDBFF',
         'description': "Border, Divider"
       },
       {
         'name': '300',
         'hex': '#8EC5FF',
         'description': "Subtle borders"
       },
       {
         'name': '400',
         'hex': '#50A2FF',
         'description': "Disabled text"
       },
       {
         'name': '500',
         'hex': '#2B7FFF',
         'description': "Secondary text"
       },
       {
         'name': '600',
         'hex': '#155DFC',
         'description': "Body text"
       },
       {
         'name': '700',
         'hex': '#1447E6',
         'description': "Headings"
       },
       {
         'name': '800',
         'hex': '#193CB8',
         'description': "Dark text"
       },
       {
         'name': '900',
         'hex': '#1C398E',
         'description': "Darkest"
       },
       {
         'name': '950',
         'hex': '#162456',
         'description': "Primary text"
       }
     ]
   },
       red: {
     'title': "Red",
     'colors': [
       {
         'name': '50',
         'hex': '#FFF2F2',
         'description': "Background"
       },
       {
         'name': '100',
         'hex': '#FFE2E2',
         'description': "Hover"
       },
       {
         'name': '200',
         'hex': '#FFC9CA',
         'description': "Border, Divider"
       },
       {
         'name': '300',
         'hex': '#FFA1A4',
         'description': "Subtle borders"
       },
       {
         'name': '400',
         'hex': '#FF623D',
         'description': "Disabled text"
       },
       {
         'name': '500',
         'hex': '#FF283D',
         'description': "Secondary text"
       },
       {
         'name': '600',
         'hex': '#F01C1C',
         'description': "Body text"
       },
       {
         'name': '700',
         'hex': '#C8001C',
         'description': "Headings"
       },
       {
         'name': '800',
         'hex': '#A5031D',
         'description': "Dark text"
       },
       {
         'name': '900',
         'hex': '#87161D',
         'description': "Darkest"
       },
       {
         'name': '950',
         'hex': '#49070B',
         'description': "Primary text"
       }
     ]
    },
         orange: {
       'title': "Orange",
       'colors': [
         {
           'name': '50',
           'hex': '#FFF7ED',
           'description': "Background"
         },
         {
           'name': '100',
           'hex': '#FFEDD5',
           'description': "Hover"
         },
         {
           'name': '200',
           'hex': '#FFD6A7',
           'description': "Border, Divider"
         },
         {
           'name': '300',
           'hex': '#FFB86A',
           'description': "Subtle borders"
         },
         {
           'name': '400',
           'hex': '#FF8904',
           'description': "Disabled text"
         },
         {
           'name': '500',
           'hex': '#FF6900',
           'description': "Secondary text"
         },
         {
           'name': '600',
           'hex': '#F5490000',
           'description': "Body text"
         },
         {
           'name': '700',
           'hex': '#CA3500',
           'description': "Headings"
         },
         {
           'name': '800',
           'hex': '#9F2D00',
           'description': "Dark text"
         },
         {
           'name': '900',
           'hex': '#7E2A0C',
           'description': "Darkest"
         },
         {
           'name': '950',
           'hex': '#441306',
           'description': "Primary text"
         }
       ]
     },
     green: {
      'title': "Green",
      'colors': [
        {
          'name': '50',
          'hex': '#F0FDF4',
          'description': "Background"
        },
        {
          'name': '100',
          'hex': '#DCFCE7',
          'description': "Hover"
        },
        {
          'name': '200',
          'hex': '#BBF7D0',
          'description': "Border, Divider"
        },
        {
          'name': '300',
          'hex': '#7BF1A8',
          'description': "Subtle borders"
        },
        {
          'name': '400',
          'hex': '#05DF72',
          'description': "Disabled text"
        },
        {
          'name': '500',
          'hex': '#00C950',
          'description': "Secondary text"
        },
        {
          'name': '600',
          'hex': '#00A63E',
          'description': "Body text"
        },
        {
          'name': '700',
          'hex': '#008235',
          'description': "Headings"
        },
        {
          'name': '800',
          'hex': '#01663C',
          'description': "Dark text"
        },
        {
          'name': '900',
          'hex': '#0D542B',
          'description': "Darkest"
        },
        {
          'name': '950',
          'hex': '#032E15',
          'description': "Primary text"
        }
      ]
     }
};

const ColorSwatch: React.FC<{ name: string; hex: string, description: string }> = ({ name, hex, description }) => {
  return (
    <div className="flex flex-col items-center rounded-md bg-white border border-gray-200">
      <div 
        className="w-full h-23"
        style={{ backgroundColor: hex }}
      />
      <div className="text-gray-600 p-3">
        <div className="font-medium text-[#000000] mb-3">{name}</div>
        <div className='text-xs text-gray-600'>{hex}</div>
        <div className="text-xs text-gray-600 mt-3">{description}</div>
      </div>
    </div>
  );
};

const ColorRow: React.FC<{ title: string; colors: Array<{ name: string; hex: string; description: string }> }> = ({ title, colors }) => {
  return (
    <div className="mb-8">
              <div className="text-sm font-medium text-gray-900 mb-4 text-[#060510]">{title}</div>
      <div className="flex items-center mb-4">
        <div className="flex gap-2">
          {colors.map((color) => (
            <ColorSwatch key={color.name} name={color.name} hex={color.hex} description={color.description} />
          ))}
        </div>
      </div>
    </div>
  );
};

export const Colors: Story = {
  render: () => {
    return (
      <div className="p-8 bg-white">
        <div className="mb-8 pb-8 border-b border-gray-200">
          <h1 className="text-2xl font-bold text-gray-900 mb-2">Colors</h1>
        </div>
        
        <div>
          <ColorRow title="Gray" colors={colorScales.gray.colors} />
          <ColorRow title="White (Transparent White Shades)" colors={colorScales.white.colors} />
          <ColorRow title="Dark (Transparent Gray 950 shades)" colors={colorScales.dark.colors} />
          <ColorRow title="Blue" colors={colorScales.blue.colors} />
          <ColorRow title="Red" colors={colorScales.red.colors} />
          <ColorRow title="Orange" colors={colorScales.orange.colors} />
          <ColorRow title="Green" colors={colorScales.green.colors} />
        </div>
      </div>
    );
  },
};
