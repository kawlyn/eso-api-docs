+++
title = "DoesActivitySetHaveMMR"
api_version = "101051"
category = "General"
+++

# DoesActivitySetHaveMMR

Checks if the specified activity set has a Matchmaking Rating (MMR) associated with it.

## Signature

```lua
DoesActivitySetHaveMMR(*integer* _activitySetId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| activitySetId | integer | The ID of the activity set to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasMMR | bool | `true` if the activity set has an MMR, otherwise `false`. |

## Example

```lua
local hasMMR = DoesActivitySetHaveMMR(activitySetId)
