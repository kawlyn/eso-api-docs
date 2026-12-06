+++
title = "AreSkillsInitialized"
api_version = "101051"
category = "General"
+++

# AreSkillsInitialized

Returns whether the skills system has finished initializing.

## Signature

```lua
AreSkillsInitialized()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None |  |  |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| areInitialized | bool | True if the skills system is initialized, false otherwise. |

## Example

```lua
if AreSkillsInitialized() then
    d("Skills are initialized")
end
