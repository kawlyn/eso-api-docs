+++
title = "GetTrackedAntiquityId"
api_version = "101051"
category = "General"
+++

# GetTrackedAntiquityId

Returns the ID of the currently tracked antiquity.

## Signature

```lua
GetTrackedAntiquityId()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| antiquityId | integer | The ID of the currently tracked antiquity. |

## Example

```lua
local trackedId = GetTrackedAntiquityId()
if trackedId == myAntiquityId then
    -- The antiquity is currently tracked
end
