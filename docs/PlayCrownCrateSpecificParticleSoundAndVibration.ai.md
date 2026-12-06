+++
title = "PlayCrownCrateSpecificParticleSoundAndVibration"
api_version = "101051"
category = "General"
+++

# PlayCrownCrateSpecificParticleSoundAndVibration

Plays a specific sound and vibration for a crown crate particle effect.

## Signature

```lua
PlayCrownCrateSpecificParticleSoundAndVibration(*integer* _crownCrateId_, *[CrownCrateParticleEffects|#CrownCrateParticleEffects]* _crownCrateTierParticleEffects_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| crownCrateId | integer | The ID of the crown crate. |
| crownCrateTierParticleEffects | [CrownCrateParticleEffects|#CrownCrateParticleEffects] | The type of particle effects to play. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
PlayCrownCrateSpecificParticleSoundAndVibration(GetCurrentCrownCrateId(), crownCrateParticleEffects)
