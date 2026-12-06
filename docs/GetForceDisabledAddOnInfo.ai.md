+++
title = "GetForceDisabledAddOnInfo"
api_version = "101051"
category = "General"
+++

# GetForceDisabledAddOnInfo

Gets information about a force-disabled add-on.

## Signature

```lua
GetForceDisabledAddOnInfo(*luaindex* _disabledAddonIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| disabledAddonIndex | luaindex | Index of the force-disabled add-on to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| addonName | string | Name of the force-disabled add-on. |
| shouldShowNotification | bool | Whether to show a notification for this add-on. |
| addonTitle | string | Title of the force-disabled add-on. |

## Example

```lua
local numDisabledAddOns = GetAddOnManager():GetNumForceDisabledAddOns()
for i = 1, numDisabledAddOns do
    local _, shouldShowNotification, addonTitle = GetForceDisabledAddOnInfo(i)
    if shouldShowNotification then
        d(addonTitle)
    end
end
