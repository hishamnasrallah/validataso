import { Sidebar } from "../Sidebar/Sidebar"
import Chat  from "../Chat/Chat"
import "./preview.scss";
import TopNavigation from "../TopNavigation/TopNavigation";


const Preview = () => {
    return (
        <div className="preview">
            <Sidebar/>
            <div>
                <TopNavigation/>
                <div className="flex">
                    <div style={{flex: 1}} className="p-4 rounded-xl bg-[#f7f7f8]">
                        <div className="flex justify-between items-center">
                            <p>{"Page name"}</p>
                            <p>One Question Per PAge</p>
                        </div>
                    </div>
            <Chat messages={[]}/>
            </div>
            </div>
        </div>
    )
}

export default Preview;