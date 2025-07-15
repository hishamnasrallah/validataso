import { UpgradeIcon } from '@/icons/UpgradeIcon';
import { Button } from '../Button/Button';
import React from 'react';
import "./upgradeInfo.scss";

interface UpgradeInfoProps {
    onClick?: () => void;
}

const UpgradeInfo: React.FC<UpgradeInfoProps> = ({ onClick }) => {
    return (
        <div className="p-4 rounded-xl overflow-hidden cursor-pointer upgradeInfo" onClick={onClick}>
            <p className="mb-[60px] text-xs text-[#9999AD] upgradeInfo-text">Upgrade to Validata+<br/><span className='upgradeInfo-text-gray'>and get</span> <span className='upgradeInfo-text-gradient'>Unlimited Reports</span></p>
            <Button size="xs" leftIcon={<UpgradeIcon/>}>Upgrade</Button>
        </div>
    )
}

export default UpgradeInfo;