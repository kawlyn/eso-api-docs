+++
title = "GetLevelUpHelpIndicesForLevel"
api_version = "101051"
category = "General"
+++

# GetLevelUpHelpIndicesForLevel

Returns the help category and help index for a specific player level regarding level-up rewards.

## Signature

```lua
GetLevelUpHelpIndicesForLevel(level)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| level | integer | The player level to check for help indices. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| helpCategoryIndex | luaindex:nilable | The help category index for the level, or nil if no help exists. |
| helpIndex | luaindex:nilable | The specific help index for the level, or nil if no help exists. |

## Example

```lua
local helpCategoryIndex, helpIndex = GetLevelUpHelpIndicesForLevel(50)
if helpCategoryIndex ~= nil then
    -- Display help text
end
