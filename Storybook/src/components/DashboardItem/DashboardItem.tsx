import { useState } from "react";
import { Badge } from "../Badge/Badge";
import { Button } from "../Button/Button";
import { Vector10Icon } from "@/icons/Vector10Icon";
import {DotsHorizontalIcon} from "@/icons/DotsHorizontalIcon";
import "./dashboardItem.scss";
import ButtonIcon from "../ButtonIcon/ButtonIcon";

interface DashboardItemProps {
    name?: string,
    description?: string,
}

const DashboardItem = ({
    name = "Demo project",
    description
}: DashboardItemProps) => {
    const [isRename, setIsRename] = useState(false);
    const [title, setTitle] = useState(name);

    return (
        <div className="dashboardItem rounded-2xl bg-[#fff]">
            <div className="px-5 pt-5 pb-4 gap-2 flex items-center">
                <Badge type="outline" size="xs" color="green">Active</Badge>
                <Badge type="outline" size="xs" color="blue">Demo project</Badge>
            </div>
            <div className="px-5 pb-3">
                {isRename ? <input type="text" value={title} onChange={(e) => {
                    setTitle(e.target.value);
                }} /> : <h3 className="text-base text-[#060510]">{title}</h3>}
                <p className="mt-1 text-sm text-[#6A6A7E]">A demo survey showcasing the complete survey creation experience.</p>
            </div>
            <div className="px-4 pb-5 flex gap-2 items-center justify-between">
                <div className="flex gap-2">
                    <Button variant="tertiary" leftIcon={<Vector10Icon/>}>
                        No responses
                    </Button>
                </div>
                <div>
                    <ButtonIcon onClick={() => {}} icon={<DotsHorizontalIcon/>}/>
                </div>
            </div>
        </div>
    )
}

export default DashboardItem;