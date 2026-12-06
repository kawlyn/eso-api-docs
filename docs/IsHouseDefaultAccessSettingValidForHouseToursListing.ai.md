+++
title = "IsHouseDefaultAccessSettingValidForHouseToursListing"
api_version = "101051"
category = "General"
+++

# IsHouseDefaultAccessSettingValidForHouseToursListing

Checks if a specific house permission default access setting is valid for use in house tours listings.

## Signature

```lua
IsHouseDefaultAccessSettingValidForHouseToursListing([HousePermissionDefaultAccessSetting] housePermissionDefaultAccessSetting)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| housePermissionDefaultAccessSetting | HousePermissionDefaultAccessSetting | The house permission default access setting to validate. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isValid | bool | True if the setting is valid for house tours listings, false otherwise. |

## Example

```lua
local accessSetting = HOUSE_PERMISSION_DEFAULT_ACCESS_SETTING_ITERATION_BEGIN
if IsHouseDefaultAccessSettingValidForHouseToursListing(accessSetting) then
    -- Logic to handle valid setting
end
