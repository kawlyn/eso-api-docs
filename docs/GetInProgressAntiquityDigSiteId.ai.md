+++
title = "GetInProgressAntiquityDigSiteId"
api_version = "101051"
category = "General"
+++

# GetInProgressAntiquityDigSiteId

Returns the unique ID of the dig site for the specified in-progress antiquity and dig site index.

## Signature

```lua
GetInProgressAntiquityDigSiteId(*luaindex* _inProgressAntiquityIndex_, *luaindex* _digSiteIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| inProgressAntiquityIndex | luaindex | The index of the in-progress antiquity. |
| digSiteIndex | luaindex | The index of the dig site within the antiquity. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| digSiteId | integer | The unique ID of the dig site. |

## Example

```lua
local digSiteId = GetInProgressAntiquityDigSiteId(antiquityIndex, digSiteIndex)
