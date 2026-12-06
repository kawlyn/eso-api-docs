+++
title = "GetWorldName"
api_version = "101051"
category = "General"
+++

# GetWorldName

Returns the name of the current world.

## Signature

```lua
GetWorldName()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| worldName | string | The name of the current world. |

## Example

```lua
local worldData = ZO_ScrollList_GetSelectedData(ZO_WorldSelectScrollList)
if worldData then
    if (GetWorldName() ~= worldData.name) or not IsConnectedToLobby() then
        if worldData.status == GetString(SI_SERVER_STATUS_UP) then
            ZO_WorldSelect:SetHidden(true)
            ZO_WorldSelect_SetSelectionEnabled(false)
            ZO_Dialogs_ShowDialog("CONNECTING_TO_REALM", nil, { mainTextParams = { worldData.name } })
        end
    end
end
