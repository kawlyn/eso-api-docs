+++
title = "GetNumEndlessDungeonLifetimeVerseAndVisionStackCounts"
api_version = "101051"
category = "General"
+++

# GetNumEndlessDungeonLifetimeVerseAndVisionStackCounts

Returns the total number of verse stacks and vision stacks (avatar and non-avatar) accumulated during the Endless Dungeon lifetime.

## Signature

```lua
GetNumEndlessDungeonLifetimeVerseAndVisionStackCounts()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| totalVerseStacks | integer | The total number of verse stacks. |
| totalNonAvatarVisionStacks | integer | The total number of non-avatar vision stacks. |
| totalAvatarVisionStacks | integer | The total number of avatar vision stacks. |

## Example

```lua
local numVerses, numNonAvatarVisions, numAvatarVisions = GetNumEndlessDungeonLifetimeVerseAndVisionStackCounts()
