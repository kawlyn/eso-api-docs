+++
title = "AreCompanionSkillsInitialized"
api_version = "101051"
category = "General"
+++

# AreCompanionSkillsInitialized

Returns whether companion skills are ready for use.

## Signature

```lua
AreCompanionSkillsInitialized()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None |  |  |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| initialized | bool | True if companion skills data is ready, false otherwise. |

## Example

```lua
if AreCompanionSkillsInitialized() then
    d("Companion skills are initialized")
end
