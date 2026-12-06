+++
title = "GetDigSpotAntiquityId"
api_version = "101051"
category = "General"
+++

# GetDigSpotAntiquityId

Returns the ID of the antiquity currently being dug up.

## Signature

```lua
GetDigSpotAntiquityId()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| antiquityId | integer | The ID of the antiquity currently being dug up. |

## Example

```lua
local antiquityId = GetDigSpotAntiquityId()
if antiquityId ~= 0 then
    local antiquityData = ANTIQUITY_DATA_MANAGER:GetAntiquityData(antiquityId)
    print(antiquityData:GetColorizedFormattedName())
end
