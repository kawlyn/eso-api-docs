+++
title = "IsSkillBuildAdvancedMode"
api_version = "101051"
category = "General"
+++

# IsSkillBuildAdvancedMode

Determines whether the skill build interface is currently in advanced mode.

## Signature

```lua
IsSkillBuildAdvancedMode()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isSkillBuildAdvancedMode | bool | Returns `true` if the skill build interface is in advanced mode, otherwise `false`. |

## Example

```lua
local isAdvanced = IsSkillBuildAdvancedMode()
if isAdvanced then
    -- Logic for advanced mode
end
