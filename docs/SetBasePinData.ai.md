+++
title = "SetBasePinData"
api_version = "101051"
category = "General"
+++

# SetBasePinData

Sets the base data for a map display pin, including type, size, texture filenames, and animation settings.

## Signature

```lua
SetBasePinData(*[MapDisplayPinType|#MapDisplayPinType]* _pinType_, *[MapArrowType|#MapArrowType]* _arrowType_, *number* _pinSize_, *number* _pinXInset_, *number* _pinYInset_, *number* _arrowSize_, *string* _textureFilename_, *string* _arrowTextureFilename_, *string* _areaTextureFilename_, *string* _aboveTextureFilename_, *string* _belowTextureFilename_, *string* _linkTextureFilename_, *string* _animation_, *string* _addedAnimation_, *string* _removedAnimation_, *[MapPinAnimationTarget|#MapPinAnimationTarget]* _animationTarget_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| pinType | [MapDisplayPinType] | The type of map pin. |
| arrowType | [MapArrowType] | The type of arrow for the pin. |
| pinSize | number | The size of the pin. |
| pinXInset | number | The horizontal inset of the pin. |
| pinYInset | number | The vertical inset of the pin. |
| arrowSize | number | The size of the arrow. |
| textureFilename | string | The filename for the pin texture. |
| arrowTextureFilename | string | The filename for the arrow texture. |
| areaTextureFilename | string | The filename for the area texture. |
| aboveTextureFilename | string | The filename for the texture above the pin. |
| belowTextureFilename | string | The filename for the texture below the pin. |
| linkTextureFilename | string | The filename for the link texture. |
| animation | string | The name of the animation. |
| addedAnimation | string | The name of the animation when the pin is added. |
| removedAnimation | string | The name of the animation when the pin is removed. |
| animationTarget | [MapPinAnimationTarget] | The target of the animation. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

No examples found in call sites.
