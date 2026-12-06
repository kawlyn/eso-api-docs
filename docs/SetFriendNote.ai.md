+++
title = "SetFriendNote"
api_version = "101051"
category = "General"
+++

# SetFriendNote

Sets the note text for a specific friend in the friends list.

## Signature

```lua
SetFriendNote(luaindex friendIndex, string note)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| friendIndex | luaindex | Index of the friend in the friends list. |
| note | string | The note text to assign to the friend. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
self.noteEditedFunction = function(displayName, note)
    for i = 1, GetNumFriends() do
        local currentDisplayName = GetFriendInfo(i)
        if currentDisplayName == displayName then
            SetFriendNote(i, note)
            return
        end
    end
end
