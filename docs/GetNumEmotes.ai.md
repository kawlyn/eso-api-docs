+++
title = "GetNumEmotes"
api_version = "101051"
category = "General"
+++

# GetNumEmotes

Returns the total number of emotes available to the player.

## Signature

```lua
GetNumEmotes()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numEmotes | integer | The total number of emotes available. |

## Example

```lua
local numEmotes = GetNumEmotes()
for emoteIndex = 1, numEmotes do
    local lockedByCollectibleId = GetEmoteCollectibleId(emoteIndex)
end
