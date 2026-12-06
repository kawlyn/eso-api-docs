+++
title = "GetNumberOfPerksUnlockedAtVeterancyRank"
api_version = "101051"
category = "General"
+++

# GetNumberOfPerksUnlockedAtVeterancyRank

Returns the number of perks unlocked at a specific veteranancy rank.

## Signature

```lua
GetNumberOfPerksUnlockedAtVeterancyRank(luaindex rank, luaindex:nilable roleIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rank | luaindex | The rank to check for unlocked perks. |
| roleIndex | luaindex:nilable | The role index to check for unlocked perks. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numUnlockedPerks | integer | The number of perks unlocked at the specified rank. |

## Example

```lua
local rank = 5
local numPerks = GetNumberOfPerksUnlockedAtVeterancyRank(rank)
for perkIndex = 1, numPerks do
    print("Perk " .. perkIndex .. " is unlocked.")
end
