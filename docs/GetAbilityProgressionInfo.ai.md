+++
title = "GetAbilityProgressionInfo"
api_version = "101051"
category = "General"
+++

# GetAbilityProgressionInfo

Returns the name, morph type, and rank of the ability progression at the specified index.

## Signature

```lua
GetAbilityProgressionInfo(*luaindex* _progressionIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| progressionIndex | luaindex | The index of the ability progression to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the ability progression. |
| morph | integer | The morph type of the ability progression. |
| rank | integer | The current rank of the ability progression. |

## Example

```lua
local _, _, rank = GetAbilityProgressionInfo(progressionIndex)
