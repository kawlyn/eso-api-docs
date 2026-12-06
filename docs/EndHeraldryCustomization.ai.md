+++
title = "EndHeraldryCustomization"
api_version = "101051"
category = "General"
+++

# EndHeraldryCustomization

Stops the process of customizing a guild's heraldry.

## Signature

```lua
EndHeraldryCustomization()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
elseif newState == SCENE_HIDDEN then
    KEYBIND_STRIP:RemoveKeybindButtonGroup(self.keybindStripDescriptor)
    EndHeraldryCustomization()
    self:SetPendingExit(false)
end
