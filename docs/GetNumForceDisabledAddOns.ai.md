+++
title = "GetNumForceDisabledAddOns"
api_version = "101051"
category = "General"
+++

# GetNumForceDisabledAddOns

Returns the number of add-ons that are force disabled.

## Signature

```lua
GetNumForceDisabledAddOns()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numDisabledAddons | integer | The number of force disabled add-ons. |

## Example

```lua
local addOnManager = GetAddOnManager()
local numDisabledAddOns = addOnManager:GetNumForceDisabledAddOns()
for i = 1, numDisabledAddOns do
    local _, shouldShowNotification, addonTitle = addOnManager:GetForceDisabledAddOnInfo(i)
end
