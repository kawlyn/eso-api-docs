+++
title = "GetEmoteCollectibleId"
api_version = "101051"
category = "Collectibles"
+++

# GetEmoteCollectibleId

Returns the collectible ID associated with the emote at the given index, or nil if the emote is not locked by a collectible.

## Signature

```lua
GetEmoteCollectibleId(luaindex emoteIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| emoteIndex | luaindex | The index of the emote. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer:nilable | The collectible ID associated with the emote, or nil if the emote is not locked. |

## Example

```lua
local numEmotes = GetNumEmotes()
for emoteIndex = 1, numEmotes do
    local lockedByCollectibleId = GetEmoteCollectibleId(emoteIndex)
    if lockedByCollectibleId then
        -- Since this function is called at load time, not accessing the collectible data manager here can facilitate loading the data manager via coroutine
        local add = IsCollectibleUnlocked(lockedByCollectibleId)
    end
end
