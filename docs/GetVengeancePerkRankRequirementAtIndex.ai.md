+++
title = "GetVengeancePerkRankRequirementAtIndex"
api_version = "101051"
category = "General"
+++

# GetVengeancePerkRankRequirementAtIndex

Returns the rank requirement for a vengeance perk at the specified index.

## Signature

```lua
GetVengeancePerkRankRequirementAtIndex(luaindex perkIndex, luaindex:nilable roleIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| perkIndex | luaindex | The index of the vengeance perk. |
| roleIndex | luaindex:nilable | The index of the role (optional). |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| rankRequirement | luaindex | The rank requirement for the specified perk. |

## Example

```lua
local perkIndex = 1
local rankRequirement = GetVengeancePerkRankRequirementAtIndex(perkIndex)
