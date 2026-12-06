+++
title = "GetInProgressAntiquityId"
api_version = "101051"
category = "General"
+++

# GetInProgressAntiquityId

Returns the ID of the active antiquity at the specified index.

## Signature

```lua
GetInProgressAntiquityId(*luaindex* _inProgressAntiquityIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| inProgressAntiquityIndex | luaindex | The index of the active antiquity. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| antiquityId | integer | The ID of the active antiquity. |

## Example

```lua
local currentId = GetInProgressAntiquityId(antiquityIndex)
