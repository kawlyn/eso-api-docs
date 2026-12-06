+++
title = "GetCrownCrateTierReactionNPCAnimation"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetCrownCrateTierReactionNPCAnimation

Returns the NPC animation event associated with a specific crown crate tier.

## Signature

```lua
GetCrownCrateTierReactionNPCAnimation(crownCrateTierId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| crownCrateTierId | integer | The ID of the crown crate tier. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| reactionEvent | CrownCrateEvent | The NPC animation event for the tier. |

## Example

```lua
local reactionEvent = GetCrownCrateTierReactionNPCAnimation(crownCrateTierId)
