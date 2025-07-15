import React, { useState } from 'react';
import { Button } from '../Button/Button';
import { ValidataIcon } from '@/icons/ValidataIcon';
import { SidebarMinIcon } from '@/icons/SidebarMinIcon';
import { PlusIcon } from '@/icons/PlusIcon';
import { ChevronBottomIcon } from '@/icons/ChevronBottomIcon';
import { MessageIcon } from '@/icons/MessageIcon';
import { AlertIcon } from '@/icons/AlertIcon';
import { HelpIcon } from '@/icons/HelpIcon';
import { SettingsIcon } from '@/icons/SettingsIcon';
import { UpgradeIcon } from '@/icons/UpgradeIcon';
import { ChevronSelectorVerticalIcon } from '@/icons/ChevronSelectorVerticalIcon';
import { Avatar } from '../Avatar/Avatar';
import UpgradeInfo from '../UpgradeInfo/UpdradeInfo';
import NotificationModal from '../NotificationModal/NotificationModal';
import { SidebarMinHoverIcon } from '@/icons/SidebarMinHoverIcon';
import { SidebarMaxIcon } from '@/icons/SidebarMaxIcon';
import { SidebarMaxHoverIcon } from '@/icons/SidebarMaxHoverIcon';
import './sidebar.scss';

interface SidebarProps {
  className?: string;
}

interface ProjectIconProps {
  letter: string;
  color: string;
  bgColor: string;
}

const ProjectIcon: React.FC<ProjectIconProps> = ({ letter, color, bgColor }) => (
  <div 
    className="w-5 h-5 rounded-md flex items-center justify-center text-xs font-semibold"
    style={{ backgroundColor: bgColor, color }}
  >
    {letter}
  </div>
);

interface ReportColorDotProps {
  color: string;
  borderColor: string;
}

const ReportColorDot: React.FC<ReportColorDotProps> = ({ color, borderColor }) => (
  <div 
    className="w-4 h-4 rounded border flex items-center justify-center"
    style={{ borderColor }}
  >
    <div 
      className="w-1 h-1 rounded-full"
      style={{ backgroundColor: color }}
    />
  </div>
);

export const Sidebar: React.FC<SidebarProps> = ({ className = '' }) => {
  const [surveysExpanded, setSurveysExpanded] = useState(true);
  const [reportsExpanded, setReportsExpanded] = useState(true);
  const [openNotification, setOpenNotification] = useState(false);
  const [openSidebar, setOpenSidebar] = useState(false);

  return (
    <aside className={`sidebar h-[960px] bg-white border-r border-[#EDEEEF] flex flex-col ${className} relative ${openSidebar ? 'sidebar-open w-[64px]' : 'w-[276px]'}`}>
      {openNotification && <div className='absolute bottom-0 pb-2' style={{left: "calc(100% - 20px)"}}>
        <NotificationModal isOpen={openNotification} onClose={() => {
          setOpenNotification(false);
        }}/>
      </div>}
      {/* Top Section with Logo */}
      <div className="h-16 px-4 py-5 flex items-center justify-between border-b border-[#EDEEEF]">
        <div className="relative">
          <div className="sidebar-logo-mobile relative overflow-hidden w-6 h-6" onClick={() => setOpenSidebar(!openSidebar)}>
            <ValidataIcon width={24} height={24} color="#060510" className='absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 sidebar-logo-mobile-icon' />
            <div className="sidebar-logo-mobile-hover relative w-6 h-6">
              <SidebarMaxIcon color="#060510" className='w-4 h-4 absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2'/>
              <SidebarMaxHoverIcon color="#060510" className='w-4 h-4 absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 bg-white'/>
            </div>
          </div>
          {/* <div className="flex items-center gap-2">
            <ValidataIcon width={24} height={24} color="#060510" />
            <span className="text-sm font-semibold text-[#060510]">Validata</span>
          </div> */}
        </div>
        <button className="relative sidebar-button-close w-4 h-4 overflow-hidden" onClick={() => setOpenSidebar(!openSidebar)}>
          <SidebarMinIcon color="#9999AD" className='w-4 h-4 absolute top-0 left-0'/>
          <SidebarMinHoverIcon color="#9999AD" className='w-4 h-4 absolute top-0 bg-white sidebar-button-close-hover'/>
        </button>
      </div>

      {/* Menu + Reports Sections */}
      <div className="flex-1 flex flex-col">
        {/* Create Survey Button + Projects */}
        <div className="p-4 space-y-4">
          <div className="relative h-[32px] sidebar-create">
          <Button 
            variant="primary" 
            size="sm" 
            leftIcon={<PlusIcon />}
            className="w-full rounded-2"
          >
            Create new survey
          </Button>
          </div>
          

          {/* Surveys Section */}
          <div className="space-y-1">
            <button 
              onClick={() => setSurveysExpanded(!surveysExpanded)}
              className="w-full flex items-center gap-1 px-1 py-1 text-sm text-[#9999AD] hover:bg-gray-50 rounded"
            >
              <ChevronBottomIcon 
                width={14} 
                height={14} 
                color="#9999AD"
                className={`transform transition-transform ${surveysExpanded ? '' : '-rotate-90'}`}
              />
              <span className="flex-1 text-left text-xs">Surveys</span>
            </button>

            {surveysExpanded && (
              <div className="space-y-1">
                <div className="flex items-center gap-2 px-1 py-2 hover:bg-gray-50 rounded-[10px]">
                  <ProjectIcon letter="D" color="#1447E6" bgColor="rgba(21, 94, 252, 0.1)" />
                  <span className="flex-1 text-sm text-[#060510] font-medium">Demo Project</span>
                </div>

                <div className="flex items-center gap-2 px-1 py-2 hover:bg-gray-50 rounded-[10px]">
                  <ProjectIcon letter="R" color="#008235" bgColor="#F0FDF4" />
                  <span className="flex-1 text-sm text-[#060510] font-medium">Remote survey</span>
                </div>

                <div className="flex items-center gap-2 px-1 py-2 hover:bg-gray-50 rounded-[10px]">
                  <ProjectIcon letter="O" color="#CB3500" bgColor="#FFF6ED" />
                  <span className="flex-1 text-sm text-[#060510] font-medium">On-site survey</span>
                </div>
              </div>
            )}
          </div>
        </div>

        {/* Reports Section */}
        <div className="flex-1 px-4 space-y-4">
          <div className="space-y-1">
            <button 
              onClick={() => setReportsExpanded(!reportsExpanded)}
              className="w-full flex items-center gap-1 px-1 py-1 text-sm text-[#9999AD] hover:bg-gray-50 rounded"
            >
              <ChevronBottomIcon 
                width={14} 
                height={14} 
                color="#9999AD"
                className={`transform transition-transform ${reportsExpanded ? '' : '-rotate-90'}`}
              />
              <span className="flex-1 text-left text-xs">Recent Analysis</span>
            </button>

            {reportsExpanded && (
              <div className="space-y-1">
                {/* Report Item 1 */}
                <div className="flex items-center gap-2 px-1 py-2 hover:bg-gray-50 rounded-[10px]">
                  <ReportColorDot color="#2B7FFF" borderColor="#DAE7FF" />
                  <span className="flex-1 text-sm text-[#6A6A7E]">Custom report</span>
                </div>

                {/* Report Item 2 */}
                <div className="flex items-center gap-2 px-1 py-2 hover:bg-gray-50 rounded-[10px]">
                  <ReportColorDot color="#FF6900" borderColor="#FFEDD5" />
                  <span className="flex-1 text-sm text-[#6A6A7E]">Custom report</span>
                </div>

                {/* Report Item 3 */}
                <div className="flex items-center gap-2 px-1 py-2 hover:bg-gray-50 rounded-[10px]">
                  <ReportColorDot color="#B9BDCE" borderColor="#EDEEEF" />
                  <span className="flex-1 text-sm text-[#6A6A7E]">Custom report</span>
                </div>
              </div>
            )}
          </div>
        </div>

        {/* Bottom Section */}
        <div className="px-4 pb-4 space-y-3">
          {/* Bottom Menu Items */}
          <div className="space-y-1">
            {/* Notifications */}
            <div className="flex items-center gap-2 px-1 py-2 hover:bg-gray-50 rounded-[10px]" onClick={() => {
              setOpenNotification(!openNotification);
            }}>
              <div className="relative">
                <AlertIcon width={16} height={16} color="#9999AD" />
              </div>
              <span className="flex-1 text-sm text-[#6A6A7E]">Notifications</span>
              <div className="px-1.5 py-0.5 bg-white border border-[#DFE1E6] rounded text-xs text-[#6A6A7E] shadow-sm">3</div>
            </div>

            {/* Support */}
            <div className="flex items-center gap-2 px-1 py-2 hover:bg-gray-50 rounded-[10px]">
              <div className="relative">
                <HelpIcon width={16} height={16} color="#9999AD" />
              </div>
              <span className="flex-1 text-sm text-[#6A6A7E]">Support</span>
            </div>

            {/* Settings */}
            <div className="flex items-center gap-2 px-1 py-2 hover:bg-gray-50 rounded-[10px]">
              <div className="relative">
                <SettingsIcon width={16} height={16} color="#9999AD" />
              </div>
              <span className="flex-1 text-sm text-[#6A6A7E]">Settings</span>
            </div>
          </div>

            
            <UpgradeInfo/>
          <div className="flex items-center gap-2 p-2 hover:bg-gray-50 rounded-xl">
            <Avatar size="32" letter="M" color="green" type="square" />
            <div className="flex-1 min-w-0">
              <div className="text-sm font-semibold text-[#060510] truncate">Maher Jilani</div>
              <div className="text-xs text-[#6A6A7E] truncate">maher@validata.so</div>
            </div>
            <ChevronSelectorVerticalIcon width={16} height={16} color="#9999AD" />
          </div>
        </div>
      </div>
    </aside>
  );
};
