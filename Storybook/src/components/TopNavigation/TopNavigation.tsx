import InviteButton from "../InviteButton/InviteButton"
import "./topNavigation.scss"
import { Button } from "../Button/Button"
import { PlusIcon } from "@/icons/PlusIcon"
import { Vector9Icon } from "@/icons/Vector9Icon"

const TopNavigation = () => {
    return (
        <div className="top-navigation bg-[#fff] p-4 flex justify-between items-center">
            <div className="top-navigation-left">
                <Button leftIcon={<PlusIcon />} variant="secondary-outline" onClick={() => {}} >Add question manually</Button>
            </div>
            <div className="top-navigation-right flex items-center gap-2">
                <InviteButton text="Invite" onClick={() => {}} />
                <Button variant="primary" leftIcon={<Vector9Icon />} onClick={() => {}} >Publish</Button>
            </div>
        </div>
    )
}

export default TopNavigation