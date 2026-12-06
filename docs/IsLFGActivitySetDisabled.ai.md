+++
title = "IsLFGActivitySetDisabled"
api_version = "101051"
category = "General"
+++

# IsLFGActivitySetDisabled

Checks whether a specific LFG activity set is disabled.

## Signature

```lua
IsLFGActivitySetDisabled(*integer* _activitySetId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| activitySetId | integer | The ID of the LFG activity set. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| disabled | bool | `true` if the activity set is disabled, otherwise `false`. |

## Example

```lua
local isDisabled = IsLFGActivitySetDisabled(12345)
