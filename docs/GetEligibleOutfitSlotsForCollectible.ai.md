+++
title = "GetEligibleOutfitSlotsForCollectible"
api_version = "101051"
category = "Collectibles"
+++

# GetEligibleOutfitSlotsForCollectible

Returns a table of outfit slots that are eligible for the specified collectible.

## Signature

```lua
GetEligibleOutfitSlotsForCollectible(collectibleId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the collectible. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| outfitSlot | Table | A table of outfit slots (integer values). |

## Example

```lua
local collectibleId = 12345
local eligibleSlots = { GetEligibleOutfitSlotsForCollectible(collectibleId) }
