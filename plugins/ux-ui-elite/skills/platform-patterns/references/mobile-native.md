# Mobile native: iOS and Android

Follow the platform. Users carry its conventions from every other app. Check the current Apple Human Interface Guidelines and Material 3 pages before final specs, since both update yearly.

## Shared rules
- Primary actions in the lower half, reachable with a thumb. Destructive actions away from the primary.
- Targets: 44 x 44 pt (iOS), 48 x 48 dp (Android), with 8 dp gaps.
- Respect safe areas, the notch, the home indicator and the keyboard. Inputs scroll into view above the keyboard.
- Support system text size (Dynamic Type, Android font scale) up to the largest setting without truncating meaning.
- Support system dark mode and reduced motion.
- Haptics to confirm meaningful actions, sparingly.
- Offline and slow network states designed.
- Notifications ask for permission at the moment they make sense, with a reason.

## iOS (Human Interface Guidelines)
- Navigation: tab bar with 3 to 5 items for top-level sections, navigation stack with swipe back from the left edge (never block it), large titles that collapse on scroll.
- Sheets for focused tasks, with detents. Action sheets for choices about the current item.
- System controls look native: switches, pickers, segmented controls, context menus with long press.
- SF Pro (or the brand face with Dynamic Type mapping). SF Symbols sized to text.
- Edge-to-edge content, materials for bars, no Android-style floating action button.

## Android (Material 3)
- Navigation bar with 3 to 5 destinations, navigation rail on tablets, navigation drawer for many sections.
- Predictive back gesture supported. Top app bar with the screen title.
- Floating action button only for the screen's single primary action.
- Material You dynamic colour where the brand allows, or brand tokens mapped to Material roles.
- Roboto Flex or the brand face mapped to the Material type scale.

## Cross-platform (React Native, Flutter)
- Share the design system, not the chrome. Use each platform's navigation, back behaviour, controls and typography.
- Test on real devices: a small iPhone (375 pt wide), a large Android, and the smallest supported Android.

## Common mobile slop
Web-style hamburger menus as the main navigation, custom tab bars that ignore the platform, tiny icon-only buttons, hover-dependent UI, long scroll pages of marketing cards inside an app, ignoring the keyboard covering inputs, blocking the swipe-back gesture.
