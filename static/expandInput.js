
(function() {
	function expandInputHeight(input) {
		// Gera um textarea oculto para medir o tamanho do texto que está sendo digitado
		let mirror = document.getElementById('expandable_input_mirror');
		if (!mirror) {
			mirror = document.createElement('textarea');
			mirror.id = 'expandable_input_mirror';
			mirror.style.position = 'absolute';
			mirror.style.top = '-9999px';
			mirror.style.left = '-9999px';
			mirror.style.height = 'auto';
			mirror.style.visibility = 'hidden';
			mirror.style.zIndex = '-1';
			document.body.appendChild(mirror);
		}
		// Copia CSS do input para o textarea oculto
		mirror.style.width = input.offsetWidth + 'px';
		mirror.style.fontSize = window.getComputedStyle(input).fontSize;
		mirror.style.fontFamily = window.getComputedStyle(input).fontFamily;
		mirror.style.lineHeight = window.getComputedStyle(input).lineHeight;
		mirror.style.padding = window.getComputedStyle(input).padding;
		mirror.style.border = window.getComputedStyle(input).border;
		mirror.value = input.value;

		// Calcular altura nova do input
		let newHeight = mirror.scrollHeight;
		input.style.height = newHeight + 'px';
	}

	function attachAutoExpand(inputSelector) {
		let elements = document.querySelectorAll(inputSelector);
		elements.forEach(function(element) {
			// altura inicial
			element.style.overflowY = 'hidden';
			element.style.resize = 'none';
			element.style.height = element.scrollHeight + 'px';
			// crescimento do input
			element.addEventListener('input', function() {
				expandInputHeight(this);
			});
		});
	}

	window.autoExpandInput = function(inputSelector) {
		attachAutoExpand(inputSelector);
	};

	// Auto-attach for .expandable_input on DOMContentLoaded
	document.addEventListener('DOMContentLoaded', function() {
		attachAutoExpand('.expandable_input');
	});
})();