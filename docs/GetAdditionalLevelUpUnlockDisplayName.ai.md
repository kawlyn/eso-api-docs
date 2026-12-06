+++
title = "GetAdditionalLevelUpUnlockDisplayName"
api_version = "101051"
category = "General"
+++

# GetAdditionalLevelUpUnlockDisplayName

Returns the display name of an additional level-up unlock for a specific level and index.

## Signature

```lua
GetAdditionalLevelUpUnlockDisplayName(*integer* _level_, *luaindex* _unlockIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| level | integer | The character level. |
| unlockIndex | luaindex | The index of the additional unlock. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| displayName | string | The display name of the additional level-up unlock. |

## Example

```lua
local level = 50
local numUnlocks = GetNumAdditionalLevelUpUnlocks(level)
for index = 1, numUnlocks do
    local name = GetAdditionalLevelUpUnlockDisplayName(level, index)
    print(name)
end
