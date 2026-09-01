import { Drawer, Divider, List, ListItemButton, ListItemText } from "@mui/material";

const menuItems = [
    {
        name: "Overview",
    },
    {
        name: "Branches",
    },
    {
        name: "ATMs",
    }
]

function Sidebar() {
    return <>
        <Drawer variant="permanent">
            <Divider />
            <List>
                {menuItems.map((item) => (
                    <ListItemButton key={item.name}>
                        <ListItemText primary={item.name} />
                    </ListItemButton>
                ))}
            </List>
        </Drawer>
    </>
}

export default Sidebar