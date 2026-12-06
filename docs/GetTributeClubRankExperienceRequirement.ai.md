+++
title = "GetTributeClubRankExperienceRequirement"
api_version = "101051"
category = "General"
+++

# GetTributeClubRankExperienceRequirement

Returns the amount of experience required to reach a specific Tribute Club rank.

## Signature

```lua
GetTributeClubRankExperienceRequirement(tributeClubRank)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| tributeClubRank | TributeClubRank | The rank to check the experience requirement for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| experienceRequirement | integer | The experience required to reach the specified rank. |

## Example

```lua
local clubRank = 1
local clubExperienceForNextRank = GetTributeClubRankExperienceRequirement(clubRank + 1)
