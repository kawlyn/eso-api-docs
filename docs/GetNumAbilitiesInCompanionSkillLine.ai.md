+++
title = "GetNumAbilitiesInCompanionSkillLine"
api_version = "101051"
category = "General"
+++

# GetNumAbilitiesInCompanionSkillLine

Returns the number of abilities associated with a given companion skill line ID.

## Signature

```lua
GetNumAbilitiesInCompanionSkillLine(*integer* _skillLineId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| skillLineId | integer | The ID of the companion skill line. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numAbilities | integer | The number of abilities in the specified skill line. |

## Example

```lua
local skillLineId = 1
for skillIndex = 1, GetNumAbilitiesInCompanionSkillLine(skillLineId) do
    print("Processing skill index: " .. skillIndex)
end
