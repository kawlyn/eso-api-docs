+++
title = "GetTributePlayerExperienceInCurrentClubRank"
api_version = "101051"
category = "General"
+++

# GetTributePlayerExperienceInCurrentClubRank

Returns the player's current experience points for the current club rank and the total experience required to reach the next rank.

## Signature

```lua
GetTributePlayerExperienceInCurrentClubRank()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| experience | integer | The current experience points for the current club rank. |
| clubRankRequirement | integer | The total experience points required to reach the next club rank. |

## Example

```lua
local currentClubExperienceForRank, maxClubExperienceForRank = GetTributePlayerExperienceInCurrentClubRank()
if maxClubExperienceForRank == 0 then
    -- Player has reached the maximum rank
end
